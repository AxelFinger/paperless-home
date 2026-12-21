#!/usr/bin/env bash
# PROTOTYP: vollständige Exportverzeichnisse, nicht für den produktiven Einsatz freigegeben.
# Zielkonzept und ausstehende Umsetzung: ../../../docs/05-backup-und-restore.md (Issue #4).
set -euo pipefail
umask 077
cd "$(dirname "$0")/.."
src=${1:?Pfad zu einer fertigen Sicherung angeben}
[[ -s "$src/documents/manifest.json" && -f "$src/.env" ]] || { echo "Ungültige Sicherung" >&2; exit 1; }
echo "Nur in einer leeren Test- oder Wiederherstellungsinstanz verwenden."
read -r -p "Leere Instanz und identische Version bestätigt? (JA): " answer
[[ "$answer" == JA ]] || exit 1
stage=$(mktemp -d export/restore.XXXXXXXX)
trap 'rm -rf -- "$stage"' EXIT
rsync -r -- "$src/documents/" "$stage/"
docker compose exec -T webserver document_importer "../$stage"
echo "Import beendet; Dokumente, Benutzer und Rechte prüfen."
