#!/bin/sh
# Sicherung vor jeder Änderung: ./safe.sh  -> legt Kopie in backup/<zeit>/ an
d=/home/claude/skill/backup/$(date +%Y%m%d_%H%M%S); mkdir -p "$d"
cp -r /home/claude/skill/*.py /home/claude/skill/widgets "$d"/ && echo "Sicherung: $d"
