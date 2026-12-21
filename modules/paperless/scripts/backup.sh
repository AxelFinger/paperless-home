#!/usr/bin/env bash
# PROTOTYP: vollständige Exportverzeichnisse, nicht für den produktiven Einsatz freigegeben.
# Zielkonzept und ausstehende Umsetzung: ../../../docs/05-backup-und-restore.md (Issue #4).
set -euo pipefail
umask 077
cd "$(dirname "$0")/.."
dest=${1:-/mnt/paperless-backup}
mountpoint -q -- "$dest" || { echo "Backup-Datenträger nicht eingehängt" >&2; exit 1; }
[[ -f .env && -d export ]] || { echo "Installation unvollständig" >&2; exit 1; }
exec 9>export/.backup.lock
flock -n 9 || { echo "Backup läuft bereits" >&2; exit 1; }
stamp=$(date -u +%Y%m%dT%H%M%SZ)
stage=$(mktemp -d export/backup.XXXXXXXX)
trap 'rm -rf -- "$stage"' EXIT
# Vorher muss der Import abgeschlossen sein.
docker compose exec -T webserver document_exporter "../$stage"
mountpoint -q -- "$dest" || exit 1
partial="$dest/.$stamp.partial"
mkdir -- "$partial"
rsync -r -- "$stage/" "$partial/documents/"
cp -- .env docker-compose.yml "$partial/"
chmod 600 "$partial/.env"
[[ -s "$partial/documents/manifest.json" ]]
sync -f "$partial"
mountpoint -q -- "$dest" || exit 1
mv -T -- "$partial" "$dest/$stamp"
sync -f "$dest"
echo "Backup erfolgreich: $dest/$stamp"
