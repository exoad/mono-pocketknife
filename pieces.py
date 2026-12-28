"""A small pack of things Mono does not ship: /calc, /coin, /dice, /pass, /now, /df, /upt, /quote, /mood, /weather.
Each is one small function that tells the user something; none of them runs anything or changes anything."""
import ast, operator, random, shutil, time

WORDS = "ash bank bell bird boat brick brook cedar cliff cloud coral crane dusk eagle ember falcon fern flint forest gate glacier grain harbor hill iris jetty kettle lake lightning maple meadow mist moon otter pine plaza quill rain ridge river sand shell stone storm sun tide timber valley vapor wren zephyr".split()
QUOTES = ["It works on my machine. — every developer", "Premature optimization is the root of all evil. — Knuth",
          "There are only two hard things in computer science: cache invalidation and naming things. — Phil Karlton",
          "Weeks of coding can save you hours of planning. — unknown", "Talk is cheap. Show me the code. — Linus Torvalds",
          "Simplicity is the soul of efficiency. — Austin Freeman", "The best way to predict the future is to invent it. — Alan Kay",
          "Debugging: being removed from something that does not understand you and that you do not understand. — Edsger Dijkstra"]
PLANTS = ["·", "🌱", "🌿", "🪴", "🌳", "🌲"]


def calc(expression):
    """Adds, takes, times, divides and powers plain numbers: /calc 2**10 + (7 - 3) * 5"""
    try:
        tree = ast.parse(expression.strip(), mode="eval")
    except SyntaxError:
        return f"I cannot read {expression!r} as a sum."
    ops = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul, ast.Div: operator.truediv,
           ast.FloorDiv: operator.floordiv, ast.Mod: operator.mod, ast.Pow: operator.pow, ast.USub: operator.neg}

    def value(node):
        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
            return node.value
        if isinstance(node, ast.BinOp) and type(node.op) in ops:
            return ops[type(node.op)](value(node.left), value(node.right))
        if isinstance(node, ast.UnaryOp) and type(node.op) in ops:
            return ops[type(node.op)](value(node.operand))
        raise ValueError(expression)

    try:
        return f"{expression} = {value(tree.body)}"
    except ZeroDivisionError:
        return "No: one cannot divide by that."
    except (ValueError, OverflowError):
        return f"I cannot read {expression!r} as a sum."


def coin():
    """Flips a coin: /coin"""
    return "heads" if random.random() < .5 else "tails"


def dice(what="1d6"):
    """Rolls dice as NdM, like 2d6 or 1d20: /dice 2d6"""
    found = __import__("re").fullmatch(r"(\d{1,3})d(\d{1,3})", what.strip().lower())
    if not found:
        return "Roll like 2d6, the count first and the sides second."
    count, sides = int(found[1]), int(found[2])
    if not 1 <= count <= 100 or not 1 <= sides <= 1000:
        return "At most 100 dice of at most 1000 sides."
    rolls = [random.randint(1, sides) for _ in range(count)]
    return f"{count}d{sides}: {' + '.join(map(str, rolls))} = {sum(rolls)}"


def passphrase(words=4):
    """A password of words to remember: /pass 5"""
    try:
        count = max(3, min(12, int(words)))
    except ValueError:
        count = 4
    return "-".join(random.choice(WORDS) for _ in range(count)) + "-" + str(random.randint(10, 99))


def now():
    """The day, the hour and how far into the year it is: /now"""
    when = time.localtime()
    year = when.tm_year
    year_days = 366 if year % 4 == 0 and (year % 100 != 0 or year % 400 == 0) else 365
    day = int(time.strftime("%j", when))
    return time.strftime("%A %Y-%m-%d %H:%M", when) + f" — day {int(day)} of {year_days}"


def df(where="~"):
    """How full the disk is where a folder stands: /df C:\\Users"""
    import os
    path = os.path.expanduser(where)
    try:
        total, used, free = shutil.disk_usage(path)
    except OSError as why:
        return f"Cannot see {path}: {why}"
    return f"{path}: {used / total:.0%} used, {free / 2**30:.1f} GiB free of {total / 2**30:.1f}"


def upt():
    """How long this computer has been up: /upt"""
    try:
        import ctypes
        ticks = ctypes.windll.kernel32.GetTickCount64() / 1000
    except Exception:
        return "Only knows this on Windows."
    hours, rest = divmod(int(ticks), 3600)
    return f"up {hours // 24}d {hours % 24}h {rest // 60}m" if hours >= 24 else f"up {hours}h {rest // 60}m"


def quote():
    """One quote about code, at random: /quote"""
    return random.choice(QUOTES)


def mood():
    """How this chat is going, as a plant: it grows with the messages: /mood"""
    items = m.s["agent"]["items"]
    shown = sum(1 for x in items if x["kind"] == "text")
    stage = min(len(PLANTS) - 1, shown // 4)
    return f"{PLANTS[stage]} {shown} messages so far — " + ["just sprouted", "taking root", "doing well", "getting tall", "a fine tree", "the forest"] [stage]


def weather(city=""):
    """The weather now from wttr.in: /weather, /weather Tokyo"""
    try:
        got = m.http("https://wttr.in/" + (city.strip() or "") + "?format=3", timeout=15)
        text = (got.text if hasattr(got, "text") else got).strip()
    except Exception:
        return "wttr.in cannot be reached."
    return text or "No word about that place."


def pocketknife():
    """What is in this pocketknife: /pocketknife"""
    return "one small thing at a time: /calc 2+2, /coin, /dice 2d6, /passphrase 4, /now, /df [where], /upt, /quote, /mood, /weather [city]"


def check(m):
    """Runs on things that cannot fail by themselves, and mood() on a made-up chat."""
    assert calc("2 + 3 * 4") == "2 + 3 * 4 = 14" and "cannot" in calc("import os") and "cannot" in calc("1/0")
    assert dice("2d2") in ("2d2: 1 + 1 = 2", "2d2: 1 + 2 = 3", "2d2: 2 + 1 = 3", "2d2: 2 + 2 = 4") and "like" in dice("x")
    assert len(passphrase(3).split("-")) == 4 and "day" in now() and "free" in df() and coin() in ("heads", "tails")
    assert quote() and upt() and "messages" in mood()
