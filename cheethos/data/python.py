REFERENCE = {
    "name": "Python",
    "categories": {
        "Variables & Types": [
            {
                "title": "Assignment & annotations",
                "code": (
                    "name = 'Ada'\n"
                    "age: int = 36\n"
                    "pi: float = 3.14159\n"
                    "ready: bool = True\n"
                    "data: bytes = b'raw'\n"
                    "nothing = None"
                ),
            },
            {
                "title": "Multiple assignment",
                "code": (
                    "a, b, c = 1, 2, 3\n"
                    "x = y = z = 0\n"
                    "first, *rest = [1, 2, 3, 4]\n"
                    "a, b = b, a  # swap"
                ),
            },
            {
                "title": "Type casting",
                "code": (
                    "int('42')\n"
                    "float('3.14')\n"
                    "str(100)\n"
                    "bool(1)          # True\n"
                    "list('abc')      # ['a', 'b', 'c']\n"
                    "tuple([1, 2])\n"
                    "set([1, 1, 2])   # {1, 2}"
                ),
            },
            {
                "title": "f-strings & formatting",
                "code": (
                    "name, n = 'Py', 3\n"
                    "f'{name}{n}'           # Py3\n"
                    "f'{n:04d}'             # 0003\n"
                    "f'{3.14159:.2f}'       # 3.14\n"
                    "f'{name!r}'            # 'Py'\n"
                    "'{0} {1}'.format('a', 'b')"
                ),
            },
        ],
        "Operators": [
            {
                "title": "Arithmetic",
                "code": (
                    "a + b    # add\n"
                    "a - b    # subtract\n"
                    "a * b    # multiply\n"
                    "a / b    # true division (float)\n"
                    "a // b   # floor division\n"
                    "a % b    # modulo\n"
                    "a ** b   # power\n"
                    "-a       # negation"
                ),
            },
            {
                "title": "Comparison & identity",
                "code": (
                    "a == b   # equal\n"
                    "a != b   # not equal\n"
                    "a < b    # less than\n"
                    "a <= b\n"
                    "a > b\n"
                    "a >= b\n"
                    "a is b       # same object\n"
                    "a is not None"
                ),
            },
            {
                "title": "Logical & membership",
                "code": (
                    "a and b\n"
                    "a or b\n"
                    "not a\n"
                    "x in [1, 2, 3]\n"
                    "key in {'a': 1}\n"
                    "'py' in 'python'"
                ),
            },
            {
                "title": "Bitwise",
                "code": (
                    "a & b    # AND\n"
                    "a | b    # OR\n"
                    "a ^ b    # XOR\n"
                    "~a       # NOT\n"
                    "a << n   # left shift\n"
                    "a >> n   # right shift"
                ),
            },
        ],
        "Control Flow": [
            {
                "title": "if / elif / else",
                "code": (
                    "if n > 0:\n"
                    "    print('positive')\n"
                    "elif n == 0:\n"
                    "    print('zero')\n"
                    "else:\n"
                    "    print('negative')\n"
                    "\n"
                    "# ternary\n"
                    "label = 'even' if n % 2 == 0 else 'odd'"
                ),
            },
            {
                "title": "match / case (3.10+)",
                "code": (
                    "match command:\n"
                    "    case 'quit' | 'exit':\n"
                    "        break\n"
                    "    case ['load', path]:\n"
                    "        load(path)\n"
                    "    case {'op': op, 'n': n}:\n"
                    "        handle(op, n)\n"
                    "    case _:\n"
                    "        print('unknown')"
                ),
            },
            {
                "title": "for / while / else",
                "code": (
                    "for i in range(5):\n"
                    "    print(i)\n"
                    "\n"
                    "for i, item in enumerate(items, start=1):\n"
                    "    print(i, item)\n"
                    "\n"
                    "while n > 0:\n"
                    "    n -= 1\n"
                    "else:\n"
                    "    print('done without break')"
                ),
            },
            {
                "title": "break / continue / pass",
                "code": (
                    "for x in data:\n"
                    "    if x is None:\n"
                    "        continue\n"
                    "    if x < 0:\n"
                    "        break\n"
                    "    process(x)\n"
                    "\n"
                    "def stub():\n"
                    "    pass"
                ),
            },
        ],
        "Functions": [
            {
                "title": "def, args, defaults",
                "code": (
                    "def greet(name: str, times: int = 1) -> str:\n"
                    "    return ('Hi ' + name + '! ') * times\n"
                    "\n"
                    "def add(*nums: int, scale: int = 1) -> int:\n"
                    "    return sum(nums) * scale\n"
                    "\n"
                    "def conf(**opts):\n"
                    "    return opts"
                ),
            },
            {
                "title": "lambda & higher-order",
                "code": (
                    "square = lambda x: x * x\n"
                    "sorted(words, key=lambda s: s.lower())\n"
                    "list(map(str.upper, ['a', 'b']))\n"
                    "list(filter(lambda n: n > 0, nums))\n"
                    "from functools import reduce\n"
                    "reduce(lambda a, b: a + b, nums, 0)"
                ),
            },
            {
                "title": "decorators",
                "code": (
                    "from functools import wraps\n"
                    "\n"
                    "def trace(fn):\n"
                    "    @wraps(fn)\n"
                    "    def wrapper(*args, **kwargs):\n"
                    "        print(fn.__name__, args)\n"
                    "        return fn(*args, **kwargs)\n"
                    "    return wrapper\n"
                    "\n"
                    "@trace\n"
                    "def add(a, b):\n"
                    "    return a + b"
                ),
            },
            {
                "title": "generators & yield",
                "code": (
                    "def count(n):\n"
                    "    i = 0\n"
                    "    while i < n:\n"
                    "        yield i\n"
                    "        i += 1\n"
                    "\n"
                    "squares = (x * x for x in range(10))\n"
                    "next(squares)"
                ),
            },
        ],
        "Classes & OOP": [
            {
                "title": "class basics",
                "code": (
                    "class Point:\n"
                    "    def __init__(self, x: float, y: float):\n"
                    "        self.x = x\n"
                    "        self.y = y\n"
                    "\n"
                    "    def dist(self) -> float:\n"
                    "        return (self.x**2 + self.y**2) ** 0.5\n"
                    "\n"
                    "    def __repr__(self) -> str:\n"
                    "        return f'Point({self.x}, {self.y})'"
                ),
            },
            {
                "title": "inheritance & super",
                "code": (
                    "class Animal:\n"
                    "    def speak(self):\n"
                    "        raise NotImplementedError\n"
                    "\n"
                    "class Dog(Animal):\n"
                    "    def __init__(self, name):\n"
                    "        super().__init__()\n"
                    "        self.name = name\n"
                    "\n"
                    "    def speak(self):\n"
                    "        return f'{self.name}: woof'"
                ),
            },
            {
                "title": "dataclasses & properties",
                "code": (
                    "from dataclasses import dataclass\n"
                    "\n"
                    "@dataclass\n"
                    "class User:\n"
                    "    name: str\n"
                    "    active: bool = True\n"
                    "\n"
                    "class Circle:\n"
                    "    def __init__(self, r):\n"
                    "        self._r = r\n"
                    "\n"
                    "    @property\n"
                    "    def area(self):\n"
                    "        return 3.14159 * self._r ** 2"
                ),
            },
            {
                "title": "dunder methods",
                "code": (
                    "class Bag:\n"
                    "    def __init__(self):\n"
                    "        self._items = []\n"
                    "\n"
                    "    def __len__(self):\n"
                    "        return len(self._items)\n"
                    "\n"
                    "    def __getitem__(self, i):\n"
                    "        return self._items[i]\n"
                    "\n"
                    "    def __iter__(self):\n"
                    "        return iter(self._items)"
                ),
            },
        ],
        "Collections": [
            {
                "title": "list",
                "code": (
                    "xs = [1, 2, 3]\n"
                    "xs.append(4)\n"
                    "xs.extend([5, 6])\n"
                    "xs.insert(0, 0)\n"
                    "xs.pop()          # remove last\n"
                    "xs[1:3]           # slice\n"
                    "xs[::-1]          # reverse copy\n"
                    "[x*2 for x in xs if x > 2]"
                ),
            },
            {
                "title": "dict",
                "code": (
                    "d = {'a': 1, 'b': 2}\n"
                    "d['c'] = 3\n"
                    "d.get('z', 0)\n"
                    "d.keys(), d.values(), d.items()\n"
                    "d.setdefault('x', [])\n"
                    "{k: v*2 for k, v in d.items()}\n"
                    "from collections import defaultdict, Counter"
                ),
            },
            {
                "title": "set & tuple",
                "code": (
                    "s = {1, 2, 3}\n"
                    "s.add(4)\n"
                    "s | {3, 5}     # union\n"
                    "s & {2, 9}     # intersection\n"
                    "s - {1}        # difference\n"
                    "t = (1, 2, 3)  # immutable\n"
                    "named = ('x', 10)"
                ),
            },
            {
                "title": "comprehensions",
                "code": (
                    "[x for x in range(10) if x % 2 == 0]\n"
                    "{c for c in 'hello'}\n"
                    "{i: i*i for i in range(5)}\n"
                    "[(i, j) for i in range(3) for j in range(2)]"
                ),
            },
        ],
        "Error Handling": [
            {
                "title": "try / except / else / finally",
                "code": (
                    "try:\n"
                    "    result = int(text)\n"
                    "except ValueError as e:\n"
                    "    print('bad input', e)\n"
                    "except (TypeError, KeyError):\n"
                    "    print('other error')\n"
                    "else:\n"
                    "    print('ok', result)\n"
                    "finally:\n"
                    "    cleanup()"
                ),
            },
            {
                "title": "raise & custom exceptions",
                "code": (
                    "class AppError(Exception):\n"
                    "    pass\n"
                    "\n"
                    "def load(path):\n"
                    "    if not path:\n"
                    "        raise AppError('path required')\n"
                    "    raise ValueError('bad') from None"
                ),
            },
            {
                "title": "context managers",
                "code": (
                    "with open('f.txt') as f:\n"
                    "    data = f.read()\n"
                    "\n"
                    "from contextlib import suppress, contextmanager\n"
                    "\n"
                    "with suppress(FileNotFoundError):\n"
                    "    open('missing.txt').read()"
                ),
            },
        ],
        "Modules & I/O": [
            {
                "title": "imports",
                "code": (
                    "import math\n"
                    "import math as m\n"
                    "from pathlib import Path\n"
                    "from collections import deque, Counter\n"
                    "from typing import Optional, Iterable\n"
                    "\n"
                    "# relative\n"
                    "from . import utils\n"
                    "from .utils import helper"
                ),
            },
            {
                "title": "files",
                "code": (
                    "from pathlib import Path\n"
                    "\n"
                    "text = Path('a.txt').read_text(encoding='utf-8')\n"
                    "Path('b.txt').write_text('hi\\n', encoding='utf-8')\n"
                    "\n"
                    "with open('c.txt', 'r', encoding='utf-8') as f:\n"
                    "    for line in f:\n"
                    "        print(line.rstrip())"
                ),
            },
            {
                "title": "json & argparse",
                "code": (
                    "import json\n"
                    "obj = json.loads('{\"a\": 1}')\n"
                    "s = json.dumps(obj, indent=2)\n"
                    "\n"
                    "import argparse\n"
                    "p = argparse.ArgumentParser()\n"
                    "p.add_argument('--name', required=True)\n"
                    "args = p.parse_args()"
                ),
            },
            {
                "title": "async basics",
                "code": (
                    "import asyncio\n"
                    "\n"
                    "async def fetch(url: str) -> str:\n"
                    "    await asyncio.sleep(0.1)\n"
                    "    return url\n"
                    "\n"
                    "async def main():\n"
                    "    results = await asyncio.gather(\n"
                    "        fetch('a'), fetch('b')\n"
                    "    )\n"
                    "\n"
                    "asyncio.run(main())"
                ),
            },
        ],
    },
}
