#!/bin/sh

set_url=$(cat /data/options.json | grep set_base_url_for_ingress | cut -d: -f2 | xargs)

if [ "$set_url" = "true" ]; then
export SEARXNG_BASE_URL

header="Authorization: Bearer $SUPERVISOR_TOKEN"

SEARXNG_BASE_URL=$(wget -qO- --header="$header" \
    "http://supervisor/addons/self/info" \
    | sed -n 's/.*"ingress_url":"\([^"]*\)".*/\1/p') #sed by ai
fi

contact_url=$(sed -n 's/.*"contact_url": *"\([^"]*\)".*/\1/p' /data/options.json)

if [ -n "$contact_url" ]; then
export SEARXNG_CONTACT_URL="$contact_url"
fi

if [ ! -f /etc/searxng/custom.sh ]; then
    cp /custom.sh /etc/searxng/custom.sh
fi

chmod +x /etc/searxng/custom.sh

exec /etc/searxng/custom.sh
