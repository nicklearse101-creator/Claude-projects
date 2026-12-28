#!/bin/sh
# The Nova into Assetto Corsa. run.sh dump | lods | ao | tex | build | all     working files: $W
export TEMP=D:/ClaudeData/tmp TMP=D:/ClaudeData/tmp BLENDER_USER_RESOURCES=D:/ClaudeData/tmp/blender_user PYTHONDONTWRITEBYTECODE=1
B="/c/Program Files/Blender Foundation/Blender 5.2/blender.exe"; D=$(cd "$(dirname "$0")"; pwd -W); export W=${W:-D:/ClaudeData/tmp/nova_ac/out}; F=${BLEND:-D:/Claude/vauxhall_nova_gte_1989/blender/nova_v4.blend}; mkdir -p $W/tex
c=$1; shift; Q='grep -vE ^(Blender|Read|Info|$)|tripo|INFO'
case "$c" in
dump) timeout 300 "$B" -b "$F" --enable-autoexec --python "$D/dump.py" -- $W 2>&1 | grep -vE "^(Blender|$)|blend  ";;
lods|ao) timeout 590 "$B" -b --factory-startup --python "$D/$c.py" -- $W "$@" 2>&1 | grep -vE "^(Blender|$)";;
tex|build|data|ext|stage) D:/Claude/vauxhall_nova_gte_1989/.venv/Scripts/python.exe "$D/$c.py" $W "$@";;
esac
