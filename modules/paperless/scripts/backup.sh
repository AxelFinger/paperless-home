#!/usr/bin/env bash
# Paperless-Export und verschlüsseltes lokales Restic-Backup.
set -Eeuo pipefail
umask 077
export LC_ALL=C
[[ $EUID -eq 0 ]] || { echo 'Als root ausführen' >&2; exit 1; }
mode=${1:-routine}
[[ $mode == routine || $mode == pre-update ]] || { echo 'Argument: routine oder pre-update' >&2; exit 1; }
exec 9>/run/lock/paperless-backup.lock
flock -n 9 || { echo 'Backup läuft bereits' >&2; exit 1; }

config=/etc/paperless-backup/mounts.conf
password=/etc/paperless-backup/restic-password
project=/srv/home-server/paperless
export_root=$project/export
target=/mnt/paperless-backup
repository=$target/restic-repository
state=/var/lib/paperless-backup
container=paperless-home-webserver-1
broker=paperless-home-broker-1
services=(/run/service/svc-consumer /run/service/svc-webserver /run/service/svc-scheduler /run/service/svc-worker)
resuming=0
install -d -m 700 "$state"
finish() {
    result=$?
    trap - EXIT INT TERM
    rm -f -- "/var/lib/samba/private/passdb.tdb.paperless-$$" "/var/lib/samba/private/secrets.tdb.paperless-$$" || true
    if (( resuming )); then
        docker exec "$container" s6-svc -u "${services[@]}" || result=1
        docker exec "$container" s6-svwait -u -a -t 120000 "${services[@]}" || result=1
    fi
    if (( result != 0 )); then date -u +%FT%TZ >"$state/last-failure"; fi
    exit "$result"
}
trap finish EXIT
trap 'exit 130' INT
trap 'exit 143' TERM

[[ -r $config && -s $password ]] || { echo 'Backup-Konfiguration oder Schlüssel fehlt' >&2; exit 1; }
source "$config"
guard() {
    /usr/local/libexec/check-home-server-mount
    [[ $(findmnt -rn -M "$target" -o UUID,FSTYPE) == "$BACKUP_UUID ext4" ]] || { echo 'Backup-Mount fehlt oder UUID falsch' >&2; return 1; }
    local available probe
    available=$(df -Pk "$target" | awk 'NR==2 {print $4}')
    [[ $available =~ ^[0-9]+$ && $available -ge 5242880 ]] || { echo 'Weniger als 5 GiB auf Backupmedium frei' >&2; return 1; }
    probe=$(mktemp "$target/.write-check.XXXXXXXX") || return 1
    rm -f -- "$probe"
}
guard
[[ -f $repository/config && -f $project/.env && -f $project/docker-compose.yml && -f /srv/home-server/samba-password/.env && -f /srv/home-server/samba-password/compose.yml && -f /srv/home-server/samba-password/Dockerfile && -f /srv/home-server/samba-password/app.py && -f /srv/home-server/samba-password/templates/change.html ]] || { echo 'Installation unvollständig' >&2; exit 1; }
docker inspect -f '{{.State.Running}}' "$container" | grep -qx true
for service in "${services[@]}"; do
    [[ $(docker exec "$container" s6-svstat -o up "$service") == true ]] || { echo 'Paperless-Dienst nicht aktiv' >&2; exit 1; }
done
[[ -z $(find "$project/consume" -type f -print -quit) ]] || { echo 'Importordner nicht leer' >&2; exit 1; }

uid=$(docker exec "$container" id -u paperless)
gid=$(docker exec "$container" id -g paperless)
[[ $uid =~ ^[0-9]+$ && $uid != 0 && $gid =~ ^[0-9]+$ ]] || exit 1
install -d -m 700 -o "$uid" -g "$gid" "$export_root/current"
install -d -m 700 "$export_root/host-config"

# Webzugriff, neue Importdateien und Scheduler stoppen; Worker geordnet beenden.
resuming=1
docker exec "$container" s6-svc -d "${services[0]}" "${services[1]}" "${services[2]}"
docker exec "$container" s6-svwait -d -a -t 120000 "${services[0]}" "${services[1]}" "${services[2]}"
docker exec "$container" s6-svc -d "${services[3]}"
docker exec "$container" s6-svwait -d -a -t 120000 "${services[3]}"
[[ -z $(find "$project/consume" -type f -print -quit) ]] || { echo 'Importdateien während Wartungsbeginn eingetroffen' >&2; exit 1; }
[[ $(docker exec "$broker" valkey-cli llen celery) == 0 ]] || { echo 'Wartende Aufgaben: Export abgebrochen' >&2; exit 1; }
guard
docker exec "$container" document_exporter --no-progress-bar --compare-checksums --compare-json --delete /usr/src/paperless/export/current
[[ -z $(find "$project/consume" -type f -print -quit) ]] || { echo 'Importdateien während des Exports eingetroffen; kein Snapshot erstellt' >&2; exit 1; }
docker exec "$container" s6-svc -u "${services[@]}"
docker exec "$container" s6-svwait -u -a -t 120000 "${services[@]}"
resuming=0

paths=(srv/home-server/paperless/.env srv/home-server/paperless/docker-compose.yml srv/home-server/samba-password/.env srv/home-server/samba-password/compose.yml srv/home-server/samba-password/Dockerfile srv/home-server/samba-password/app.py srv/home-server/samba-password/templates/change.html etc/fstab)
for path in etc/passwd etc/group etc/docker etc/containerd etc/ssh/sshd_config etc/NetworkManager/system-connections etc/samba/smb.conf etc/samba/username.map etc/samba/scanner-password etc/paperless-backup/mounts.conf etc/systemd/system/docker.service.d etc/systemd/system/containerd.service.d etc/systemd/system/smbd.service.d etc/systemd/system/home-server-check.service etc/systemd/system/home-server-check.timer etc/systemd/system/paperless-backup.service etc/systemd/system/paperless-backup.timer usr/local/libexec/check-home-server-mount usr/local/libexec/check-share-mount usr/local/sbin/paperless-backup usr/local/sbin/paperless-restore; do
    [[ ! -e /$path ]] || paths+=("$path")
done
tar -C / -cf "$export_root/host-config/config.tar.tmp" "${paths[@]}"
mv -f "$export_root/host-config/config.tar.tmp" "$export_root/host-config/config.tar"
for name in passdb secrets; do
    db=/var/lib/samba/private/$name.tdb
    if [[ -f $db ]]; then
        temporary=$db.paperless-$$
        [[ ! -e $temporary ]] || exit 1
        tdbbackup -r -s ".paperless-$$" "$db"
        [[ -s $temporary ]] || { echo 'Samba-Kontosicherung fehlgeschlagen' >&2; exit 1; }
        mv -f "$temporary" "$export_root/host-config/samba-$name.tdb"
        chmod 600 "$export_root/host-config/samba-$name.tdb"
    fi
done
guard
restic_args=(-r "$repository" --password-file "$password")
backup_args=(--tag "$mode")
if [[ $mode == routine ]] && restic backup --help | grep -- --skip-if-unchanged >/dev/null; then
    backup_args+=(--skip-if-unchanged)
fi
cd "$export_root"
restic "${restic_args[@]}" backup "${backup_args[@]}" current host-config
guard
restic "${restic_args[@]}" check
guard
if [[ ${PAPERLESS_BACKUP_KEEP_HISTORY:-0} == 1 ]]; then
    echo 'Snapshot-Aufbewahrungspflege für diesen Lauf ausgelassen; vorhandene Snapshots bleiben erhalten'
else
    # Getrennte Tags verhindern, dass die Spezialregel reguläre Wochenstände löscht.
    restic "${restic_args[@]}" forget --tag routine --keep-last 2 --keep-weekly 8 --keep-monthly 6
    restic "${restic_args[@]}" forget --tag pre-update --keep-last 3
fi
guard
restic "${restic_args[@]}" prune
guard
restic "${restic_args[@]}" check
date -u +%FT%TZ >"$state/last-success.tmp"
mv -f "$state/last-success.tmp" "$state/last-success"
rm -f -- "$state/last-failure"
echo 'Paperless-Backup erfolgreich'
