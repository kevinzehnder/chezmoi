#!/bin/sh
# Wait for the old shell to exit (and release its instance lock) before starting.
uid=$(id -u)
if pgrep -u "$uid" -x noctalia >/dev/null; then
    pkill -u "$uid" -x noctalia || true
fi
attempt=0
while pgrep -u "$uid" -x noctalia >/dev/null; do
    attempt=$((attempt + 1))
    if [ "$attempt" -ge 100 ]; then
        printf 'Noctalia did not exit within 10 seconds; refusing to start a duplicate.\n' >&2
        exit 1
    fi
    sleep 0.1
done
exec /usr/bin/noctalia
