# mono-pocketknife

Many small blades in one fold: the things a bare Mono does not have, each a small command that tells the user something and changes nothing.

- `/calc 2+2` — arithmetic, and nothing else runs
- `/coin`, `/dice 2d6` — chance
- `/passphrase 4` — a password of words
- `/now`, `/df [where]`, `/upt` — the day, the disk, the uptime
- `/quote` — a quote about code
- `/mood` — a plant that grows with the chat
- `/weather [city]` — wttr.in (the one that touches the net)
- `/pocketknife` — the list itself

## Put it in

One new piece, nothing else changed:

    m.define("pocketknife", <the whole of pieces.py>)

`check(m)` runs offline, so a Mono can verify it before it goes live.

## Take it out

    /m.remove("pocketknife")
