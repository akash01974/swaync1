# Swaync

Configuration files for swaync. To use copy & paste to your `~/.config`, ***but*** [see the note bellow](#buttons-grid)


## buttons-grid

> [!IMPORTANT]
> `buttons-grid` module uses four of [my scripts](../../.local/bin/). ***That means you can't really just copy it and it will work out of the box.***

By default, `config.json` will look to `~/.local/bin/` for these scripts:

- [`powerprofile`](../../.local/bin/powerprofile): Sets quiet / balanced mode.

- [`caffeine`](../../.local/bin/caffeine): idle inhibitor

- [`mictoggle`](../../.local/bin/mictoggle): toggles microphone state on / off

- [`themesw`](../../.local/bin/themesw): Sets light theme on click

You can replace buttons definitions with some of yours, or copy these scripts into `~/.local/bin/`
