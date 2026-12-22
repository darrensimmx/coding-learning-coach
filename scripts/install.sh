#!/bin/sh
set -eu

usage() {
    printf 'Usage: %s [--dest DIR] [coding-learning-coach|btw-side-chat ...]\n' "$0"
}

fail() {
    printf '%s\n' "$*" >&2
    exit 1
}

case ${1-} in
    -h|--help)
        usage
        exit 0
        ;;
    --dest)
        [ "$#" -ge 2 ] && [ -n "$2" ] || fail '--dest requires a directory'
        destination=$2
        shift 2
        ;;
    *)
        destination=${HOME:?Set HOME or pass --dest}/.claude/skills
        ;;
esac

[ "$#" -gt 0 ] || set -- coding-learning-coach btw-side-chat
for skill do
    case $skill in
        coding-learning-coach|btw-side-chat) ;;
        *) fail "Unknown skill: $skill" ;;
    esac
done

repo_dir=$(CDPATH= cd -P "$(dirname "$0")/.." && pwd)

# Resolve existing symlinks before creating any part of the destination.
case $destination in
    /*) directory= ;;
    *) directory=$(pwd -P) ;;
esac
remaining=$destination
while [ -n "$remaining" ]; do
    component=${remaining%%/*}
    remaining=${remaining#"$component"}
    remaining=${remaining#/}
    case $component in
        ''|.) ;;
        ..) directory=${directory%/*} ;;
        *)
            directory=${directory%/}/$component
            if [ -e "$directory" ] || [ -L "$directory" ]; then
                directory=$(CDPATH= cd -P "$directory" && pwd -P) ||
                    fail "Cannot access destination path: $destination"
            fi
            ;;
    esac
done
destination=${directory:-/}
case $destination in
    "$repo_dir"/skills/coding-learning-coach|"$repo_dir"/skills/coding-learning-coach/*|\
    "$repo_dir"/skills/btw-side-chat|"$repo_dir"/skills/btw-side-chat/*)
        fail "Cannot install inside a skill source: $destination"
        ;;
esac

mkdir -p "$destination"
lock_dir=$destination/.coding-learning-coach-install
mkdir "$lock_dir" || fail "Cannot acquire the installer lock at $lock_dir"
trap 'rm -rf "$lock_dir"' 0
trap 'exit 1' HUP INT TERM

# Check all selected destinations and stage new copies before publishing any.
for skill do
    source=$repo_dir/skills/$skill
    target=$destination/$skill
    [ -f "$source/SKILL.md" ] || fail "Missing skill files in $source"
    if [ -e "$target" ] || [ -L "$target" ]; then
        if [ -L "$target" ] || [ ! -d "$target" ] || ! diff -r "$source" "$target" >/dev/null; then
            fail "Existing installation differs: $target"
        fi
    elif [ ! -d "$lock_dir/$skill" ]; then
        cp -R "$source" "$lock_dir/$skill"
    fi
done

for skill do
    if [ -d "$lock_dir/$skill" ]; then
        mv "$lock_dir/$skill" "$destination/$skill"
        printf 'Installed %s in %s/%s\n' "$skill" "$destination" "$skill"
    else
        printf 'Already installed %s in %s/%s\n' "$skill" "$destination" "$skill"
    fi
done
