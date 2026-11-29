# Upstream scaffold

Groundskeeper adapts the native packaging scaffold from
[obra/superpowers](https://github.com/obra/superpowers), version **7.0.2**, pinned
to commit **22f0b463e7a5e579904dd6211a520321035526f7** (tag `v7.0.2`).

The upstream source was read without modification. Its MIT license and
`Copyright (c) 2025 Jesse Vincent` attribution are retained verbatim in LICENSE.
Groundskeeper contributors maintain this adaptation; upstream publisher contact
details are not represented as this pack's contacts.

Adapted files:

- `.claude-plugin/plugin.json`
- `.claude-plugin/marketplace.json`
- `.codex-plugin/plugin.json`
- `.agents/plugins/marketplace.json`
- `.cursor-plugin/plugin.json`

Retained unchanged: `LICENSE`.

Names, descriptions, version and maintainer fields identify Groundskeeper. The local
development catalogs are named `groundskeeper-dev`. Native Codex catalog resolution
retains the upstream relative URL source and its availability/authentication
policy; all manifest and catalog plugin versions are synchronized. Codex declares
`skills: "./skills/"` and an explicit empty hooks object. Cursor declares the same
skills directory and omits the inherited hooks path. No hooks are copied.

Upstream development-workflow skills, assets, services and other adapters are not
part of this adaptation. The four domain skills are authored separately after
their recorded synthetic baselines. No Muse Code manifest is included.
