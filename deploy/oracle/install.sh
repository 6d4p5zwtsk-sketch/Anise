#!/usr/bin/env bash
set -euo pipefail

REPO_URL="https://github.com/6d4p5zwtsk-sketch/Anise.git"
APP_ROOT="/opt/anise"
APP_DIR="${APP_ROOT}/app"
SERVICE_FILE="/etc/systemd/system/anise-bot.service"
ENV_FILE="/etc/anise-bot.env"

if [[ "${EUID}" -ne 0 ]]; then
  echo "Run this installer with sudo or as root." >&2
  exit 1
fi

if [[ -e "${ENV_FILE}" ]]; then
  echo "${ENV_FILE} already exists; refusing to replace existing bot secrets." >&2
  exit 1
fi

if ! command -v apt-get >/dev/null 2>&1; then
  echo "This installer supports Ubuntu/Debian images with apt-get." >&2
  exit 1
fi

echo "Installing Python and Git..."
apt-get update
apt-get install -y ca-certificates git python3 python3-venv

if ! id anise >/dev/null 2>&1; then
  useradd --system --create-home --home-dir "${APP_ROOT}" --shell /usr/sbin/nologin anise
fi
install -d -o anise -g anise "${APP_ROOT}"

if [[ ! -d "${APP_DIR}/.git" ]]; then
  if [[ -e "${APP_DIR}" ]]; then
    echo "${APP_DIR} already exists but is not a Git checkout; refusing to overwrite it." >&2
    exit 1
  fi
  git clone --depth 1 "${REPO_URL}" "${APP_DIR}"
else
  git -C "${APP_DIR}" pull --ff-only
fi

chown -R anise:anise "${APP_DIR}"
python3 -m venv "${APP_ROOT}/venv"
"${APP_ROOT}/venv/bin/pip" install --upgrade pip
"${APP_ROOT}/venv/bin/pip" install -r "${APP_DIR}/requirements.txt"

echo
echo "Enter the NEW bot token after revoking the token previously shared in chat."
read -r -s -p "New Telegram BOT_TOKEN: " BOT_TOKEN
echo
if [[ ! "${BOT_TOKEN}" =~ ^[0-9]+:[A-Za-z0-9_-]+$ ]]; then
  echo "The Telegram token format looks incorrect." >&2
  exit 1
fi

read -r -s -p "OpenAI API key for the optional AI adviser (press Enter to skip): " OPENAI_API_KEY
echo
if [[ -n "${OPENAI_API_KEY}" && ! "${OPENAI_API_KEY}" =~ ^[A-Za-z0-9_-]+$ ]]; then
  echo "The OpenAI key contains unexpected characters; enter it again when configuring the service." >&2
  exit 1
fi

umask 077
{
  printf 'BOT_TOKEN=%s\n' "${BOT_TOKEN}"
  printf 'ADMIN_CHAT_ID=0\n'
  if [[ -n "${OPENAI_API_KEY}" ]]; then
    printf 'OPENAI_API_KEY=%s\n' "${OPENAI_API_KEY}"
  fi
  printf 'OPENAI_MODEL=gpt-6-luna\n'
} > "${ENV_FILE}"
chown root:anise "${ENV_FILE}"
chmod 0640 "${ENV_FILE}"

cat > "${SERVICE_FILE}" <<'UNIT'
[Unit]
Description=ANISÉ Telegram ordering bot
Wants=network-online.target
After=network-online.target

[Service]
Type=simple
User=anise
Group=anise
WorkingDirectory=/opt/anise/app
EnvironmentFile=/etc/anise-bot.env
ExecStart=/opt/anise/venv/bin/python /opt/anise/app/bot.py
Restart=always
RestartSec=5
UMask=0077
NoNewPrivileges=true
PrivateTmp=true
ProtectSystem=full
ProtectHome=true

[Install]
WantedBy=multi-user.target
UNIT

cat > /usr/local/sbin/anise-set-admin-id <<'SETADMIN'
#!/usr/bin/env bash
set -euo pipefail
if [[ "${EUID}" -ne 0 ]]; then
  echo "Run this command with sudo." >&2
  exit 1
fi
read -r -p "Admin Telegram chat ID (get it by sending /id to the bot): " ADMIN_CHAT_ID
if [[ ! "${ADMIN_CHAT_ID}" =~ ^-?[0-9]+$ || "${ADMIN_CHAT_ID}" == "0" ]]; then
  echo "Enter a valid non-zero numeric chat ID." >&2
  exit 1
fi
ENV_FILE="/etc/anise-bot.env"
TMP_FILE="$(mktemp)"
awk -v id="${ADMIN_CHAT_ID}" '
  /^ADMIN_CHAT_ID=/ { print "ADMIN_CHAT_ID=" id; found=1; next }
  { print }
  END { if (!found) exit 1 }
' "${ENV_FILE}" > "${TMP_FILE}"
chmod 0640 "${TMP_FILE}"
chown root:anise "${TMP_FILE}"
mv "${TMP_FILE}" "${ENV_FILE}"
systemctl restart anise-bot.service
echo "Admin chat is configured; the bot has restarted."
SETADMIN
chmod 0750 /usr/local/sbin/anise-set-admin-id

systemctl daemon-reload
systemctl enable --now anise-bot.service

echo
echo "Anise bot service is installed and enabled."
echo "Send /start and /id to the bot, then set the admin chat ID:"
echo "  sudo anise-set-admin-id"
echo "Check status with: sudo systemctl status anise-bot"
echo "View logs with: sudo journalctl -u anise-bot -f"
