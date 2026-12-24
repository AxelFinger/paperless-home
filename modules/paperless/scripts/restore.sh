#!/usr/bin/env bash
# Restic nur in ein neues, isoliertes Verzeichnis auf der Daten-SSD auspacken.
set -Eeuo pipefail
umask 077
[[ $EUID -eq 0 ]] || { echo 'Als root ausführen' >&2; exit 1; }
snapshot=${1:-latest}
[[ $snapshot == latest || $snapshot =~ ^[[:xdigit:]]{8,64}$ ]] || { echo 'Ungültige Snapshot-ID' >&2; exit 1; }
source /etc/paperless-backup/mounts.conf
/usr/local/libexec/check-home-server-mount
[[ $(findmnt -rn -M /mnt/paperless-backup -o UUID,FSTYPE) == "$BACKUP_UUID ext4" ]] || { echo 'Backup-Mount fehlt oder UUID falsch' >&2; exit 1; }
root=/srv/home-server/paperless/export/restore-tests
[[ ! -L $root ]] || { echo 'Restore-Verzeichnis darf kein Symlink sein' >&2; exit 1; }
install -d -m 700 -o root -g root "$root"
[[ $(realpath -e "$root") == "$root" ]] || { echo 'Restore-Pfad unerwartet' >&2; exit 1; }
destination=$(mktemp -d "$root/restore-XXXXXXXX")
restic -r /mnt/paperless-backup/restic-repository --password-file /etc/paperless-backup/restic-password restore "$snapshot" --target "$destination"
printf 'Isoliertes Restore-Verzeichnis: %s\n' "$destination"
printf '%s\n' 'Für einen Import eine leere Testinstanz gleicher Version verwenden; produktive Daten nicht überschreiben.'
