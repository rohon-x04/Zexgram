# Zexgram

<p align="center"><strong>⚡ ZEXGRAM</strong><br><em>Modern Telegram MTProto framework for Python</em><br>Built and maintained by <a href="https://github.com/rohon-x04">rohon_x04</a></p>

<p align="center"><img alt="Python 3.10+" src="https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python"><img alt="Async" src="https://img.shields.io/badge/Async--first-06B6D4?style=for-the-badge"><img alt="License" src="https://img.shields.io/badge/License-LGPL--3.0--or--later-8B5CF6?style=for-the-badge"></p>

Zexgram is an asynchronous Telegram MTProto framework for user clients and bots. It includes a rich-message and interactive-widget extension under the Zexgram namespace.

> **Status:** Initial integration scaffold. The core API remains compatible with its upstream MTProto foundation and is exposed through the `zexgram` import namespace. Validate extension compatibility and run tests before a stable release.

## Features
- Async Telegram MTProto client and bot foundation.
- Sessions, storage, handlers, filters, types and raw API access.
- Rich messages, buttons and interactive HTML widgets.
- Python 3.10+ and the existing development/test tooling.

## Install
```bash
python -m pip install -e .
python -m pip install -e ".[rich-ui]"  # optional rich-message dependencies
```

## Quick start
```python
from zexgram import Client, filters

app = Client("my_account", api_id=12345, api_hash="YOUR_API_HASH")


@app.on_message(filters.private)
async def hello(client, message):
    await message.reply_text("Hello from Zexgram!")


app.run()
```

For existing Pyrogram-style projects, the original `pyrogram` compatibility namespace is retained.

## Rich UI extension
The extension is included under `zexgram_integrations/rich_ui`. Import its modules from that namespace after installing the optional dependencies. The convenience facade is available as `zexgram.rich_ui`.

## Development
```bash
python -m pip install -e ".[rich-ui]"
python -m pytest -q
```
Do not commit API hashes, bot tokens, session files or other credentials.

## Source lineage and licensing
The MTProto core retains its upstream LGPL-3.0-or-later terms and notices in `COPYING`, `COPYING.lesser` and `NOTICE`. The rich-UI extension includes third-party code distributed under the MIT license; the original license text is retained in `THIRD-PARTY-MIT-LICENSE`. Keep all required notices when redistributing.

Zexgram does not claim authorship of upstream code. The Zexgram project integration and packaging are maintained by **rohon_x04**.

## Maintainer
**rohon_x04** — https://github.com/rohon-x04

## GitHub topics
`zexgram` `telegram` `mtproto` `telegram-api` `python` `asyncio` `telegram-bot` `telegram-client` `rich-messages` `widgets` `framework`
