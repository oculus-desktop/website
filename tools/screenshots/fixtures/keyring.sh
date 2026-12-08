#!/bin/sh
# Fictional saved passwords for the Keyring screenshots. Run in the VM user's session.
store() { printf 'not-a-real-password' | secret-tool store --label="$1" "$2" "$3" "$4" "$5"; }
store "Mail (alex@example.com)" service imap.example.com username alex@example.com
store "Calendar (alex@example.com)" service caldav.example.com username alex@example.com
store "Home Wi-Fi (Riverside)" setting 802-11-wireless-security ssid Riverside
store "Photo library (photos.example.com)" service photos.example.com username alex
store "Git over HTTPS (git.example.com)" server git.example.com user arivera
