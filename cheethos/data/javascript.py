REFERENCE = {
    "name": "JavaScript / Node",
    "categories": {
        "Variables & Types": [
            {
                "title": "let / const / var",
                "code": (
                    "const PI = 3.14159;      // block, immutable binding\n"
                    "let count = 0;           // block, reassignable\n"
                    "var legacy = true;       // function-scoped\n"
                    "\n"
                    "let name = 'Ada';\n"
                    "let age = 36;\n"
                    "let ready = true;\n"
                    "let nothing = null;\n"
                    "let missing = undefined;"
                ),
            },
            {
                "title": "typeof & conversions",
                "code": (
                    "typeof 42          // 'number'\n"
                    "typeof 'hi'        // 'string'\n"
                    "typeof true        // 'boolean'\n"
                    "typeof undefined   // 'undefined'\n"
                    "typeof null        // 'object'  (quirk)\n"
                    "typeof {}          // 'object'\n"
                    "Array.isArray([])  // true\n"
                    "\n"
                    "Number('42')\n"
                    "String(100)\n"
                    "Boolean(1)\n"
                    "parseInt('ff', 16)"
                ),
            },
            {
                "title": "template literals",
                "code": (
                    "const name = 'Node';\n"
                    "const n = 20;\n"
                    "`Hello, ${name}!`\n"
                    "`v${n}.0`\n"
                    "`line1\\nline2`\n"
                    "String.raw`C:\\path\\file`"
                ),
            },
            {
                "title": "destructuring",
                "code": (
                    "const [a, b, ...rest] = [1, 2, 3, 4];\n"
                    "const {x, y: yy = 0} = {x: 10};\n"
                    "const {user: {id}} = data;\n"
                    "function f({name = 'anon'} = {}) {}\n"
                    "const copy = {...obj, extra: 1};"
                ),
            },
        ],
        "Operators": [
            {
                "title": "Arithmetic & assignment",
                "code": (
                    "a + b, a - b, a * b, a / b, a % b\n"
                    "a ** b              // exponent\n"
                    "++a, a++, --a, a--\n"
                    "a += 1; a *= 2;\n"
                    "'hi' + 1            // 'hi1' (coercion)"
                ),
            },
            {
                "title": "Comparison",
                "code": (
                    "a === b    // strict equal (prefer)\n"
                    "a !== b\n"
                    "a == b     // loose (coerces)\n"
                    "a != b\n"
                    "a < b, a <= b, a > b, a >= b\n"
                    "Object.is(NaN, NaN)  // true"
                ),
            },
            {
                "title": "Logical & nullish",
                "code": (
                    "a && b\n"
                    "a || b\n"
                    "!a\n"
                    "a ?? b           // null/undefined only\n"
                    "obj?.prop        // optional chaining\n"
                    "fn?.()\n"
                    "arr?.[0]\n"
                    "x ||= defaultVal\n"
                    "x ??= fallback"
                ),
            },
            {
                "title": "Bitwise & other",
                "code": (
                    "a & b, a | b, a ^ b, ~a\n"
                    "a << n, a >> n, a >>> n\n"
                    "typeof x\n"
                    "x instanceof Array\n"
                    "delete obj.key\n"
                    "'key' in obj\n"
                    "void 0"
                ),
            },
        ],
        "Control Flow": [
            {
                "title": "if / else / ternary",
                "code": (
                    "if (n > 0) {\n"
                    "  console.log('positive');\n"
                    "} else if (n === 0) {\n"
                    "  console.log('zero');\n"
                    "} else {\n"
                    "  console.log('negative');\n"
                    "}\n"
                    "\n"
                    "const label = n % 2 === 0 ? 'even' : 'odd';"
                ),
            },
            {
                "title": "switch",
                "code": (
                    "switch (cmd) {\n"
                    "  case 'quit':\n"
                    "  case 'exit':\n"
                    "    break;\n"
                    "  case 'help':\n"
                    "    showHelp();\n"
                    "    break;\n"
                    "  default:\n"
                    "    console.log('unknown');\n"
                    "}"
                ),
            },
            {
                "title": "loops",
                "code": (
                    "for (let i = 0; i < n; i++) {}\n"
                    "\n"
                    "for (const item of items) {}\n"
                    "for (const [i, v] of items.entries()) {}\n"
                    "for (const key in obj) {}\n"
                    "\n"
                    "while (cond) {}\n"
                    "do { } while (cond);"
                ),
            },
            {
                "title": "break / continue / labels",
                "code": (
                    "outer: for (const row of grid) {\n"
                    "  for (const cell of row) {\n"
                    "    if (cell == null) continue;\n"
                    "    if (cell < 0) break outer;\n"
                    "    use(cell);\n"
                    "  }\n"
                    "}"
                ),
            },
        ],
        "Functions": [
            {
                "title": "function forms",
                "code": (
                    "function add(a, b = 0) {\n"
                    "  return a + b;\n"
                    "}\n"
                    "\n"
                    "const mul = function (a, b) {\n"
                    "  return a * b;\n"
                    "};\n"
                    "\n"
                    "const square = (x) => x * x;\n"
                    "const greet = (name) => {\n"
                    "  return `Hi ${name}`;\n"
                    "};"
                ),
            },
            {
                "title": "rest / spread / arguments",
                "code": (
                    "function sum(...nums) {\n"
                    "  return nums.reduce((a, b) => a + b, 0);\n"
                    "}\n"
                    "\n"
                    "sum(...[1, 2, 3]);\n"
                    "Math.max(...nums);\n"
                    "\n"
                    "// classic\n"
                    "function legacy() {\n"
                    "  return Array.from(arguments);\n"
                    "}"
                ),
            },
            {
                "title": "closures & IIFE",
                "code": (
                    "function makeCounter() {\n"
                    "  let n = 0;\n"
                    "  return () => ++n;\n"
                    "}\n"
                    "const next = makeCounter();\n"
                    "\n"
                    "(function () {\n"
                    "  console.log('IIFE');\n"
                    "})();"
                ),
            },
            {
                "title": "async / await / Promise",
                "code": (
                    "async function load(url) {\n"
                    "  const res = await fetch(url);\n"
                    "  if (!res.ok) throw new Error(res.status);\n"
                    "  return res.json();\n"
                    "}\n"
                    "\n"
                    "Promise.all([p1, p2])\n"
                    "  .then(([a, b]) => console.log(a, b))\n"
                    "  .catch(console.error);"
                ),
            },
        ],
        "Objects & Classes": [
            {
                "title": "object literals",
                "code": (
                    "const user = {\n"
                    "  name: 'Ada',\n"
                    "  age: 36,\n"
                    "  greet() {\n"
                    "    return `Hi ${this.name}`;\n"
                    "  },\n"
                    "};\n"
                    "\n"
                    "user.email = 'a@b.c';\n"
                    "delete user.age;\n"
                    "Object.keys(user);\n"
                    "Object.assign({}, user, {role: 'dev'});"
                ),
            },
            {
                "title": "class syntax",
                "code": (
                    "class Point {\n"
                    "  static origin = new Point(0, 0);\n"
                    "\n"
                    "  constructor(x, y) {\n"
                    "    this.x = x;\n"
                    "    this.y = y;\n"
                    "  }\n"
                    "\n"
                    "  get dist() {\n"
                    "    return Math.hypot(this.x, this.y);\n"
                    "  }\n"
                    "\n"
                    "  toString() {\n"
                    "    return `Point(${this.x}, ${this.y})`;\n"
                    "  }\n"
                    "}"
                ),
            },
            {
                "title": "inheritance",
                "code": (
                    "class Animal {\n"
                    "  constructor(name) {\n"
                    "    this.name = name;\n"
                    "  }\n"
                    "  speak() {\n"
                    "    return '...';\n"
                    "  }\n"
                    "}\n"
                    "\n"
                    "class Dog extends Animal {\n"
                    "  speak() {\n"
                    "    return `${this.name}: woof`;\n"
                    "  }\n"
                    "}"
                ),
            },
            {
                "title": "this / bind / private",
                "code": (
                    "class Counter {\n"
                    "  #n = 0;              // private field\n"
                    "  inc = () => ++this.#n; // arrow keeps this\n"
                    "  value() { return this.#n; }\n"
                    "}\n"
                    "\n"
                    "const obj = { n: 1, get: function () { return this.n; } };\n"
                    "const get = obj.get.bind(obj);"
                ),
            },
        ],
        "Arrays & Collections": [
            {
                "title": "array methods",
                "code": (
                    "const xs = [1, 2, 3];\n"
                    "xs.push(4); xs.pop();\n"
                    "xs.unshift(0); xs.shift();\n"
                    "xs.slice(1, 3);\n"
                    "xs.splice(1, 1, 9);\n"
                    "xs.map((x) => x * 2);\n"
                    "xs.filter((x) => x > 1);\n"
                    "xs.reduce((a, b) => a + b, 0);\n"
                    "xs.find((x) => x > 2);\n"
                    "xs.includes(2);"
                ),
            },
            {
                "title": "Map / Set",
                "code": (
                    "const m = new Map();\n"
                    "m.set('a', 1);\n"
                    "m.get('a');\n"
                    "m.has('a');\n"
                    "m.delete('a');\n"
                    "[...m.entries()];\n"
                    "\n"
                    "const s = new Set([1, 2, 2, 3]);\n"
                    "s.add(4);\n"
                    "s.has(2);"
                ),
            },
            {
                "title": "iteration helpers",
                "code": (
                    "xs.forEach((v, i) => console.log(i, v));\n"
                    "xs.every((x) => x > 0);\n"
                    "xs.some((x) => x < 0);\n"
                    "xs.flatMap((x) => [x, x * 2]);\n"
                    "xs.sort((a, b) => a - b);\n"
                    "[...xs].reverse();"
                ),
            },
        ],
        "Error Handling": [
            {
                "title": "try / catch / finally",
                "code": (
                    "try {\n"
                    "  JSON.parse(text);\n"
                    "} catch (err) {\n"
                    "  console.error(err.message);\n"
                    "} finally {\n"
                    "  cleanup();\n"
                    "}"
                ),
            },
            {
                "title": "throw & custom Error",
                "code": (
                    "class AppError extends Error {\n"
                    "  constructor(message, code) {\n"
                    "    super(message);\n"
                    "    this.name = 'AppError';\n"
                    "    this.code = code;\n"
                    "  }\n"
                    "}\n"
                    "\n"
                    "throw new AppError('fail', 400);"
                ),
            },
            {
                "title": "Promise errors",
                "code": (
                    "async function run() {\n"
                    "  try {\n"
                    "    await risky();\n"
                    "  } catch (e) {\n"
                    "    console.error(e);\n"
                    "  }\n"
                    "}\n"
                    "\n"
                    "risky().catch((e) => console.error(e));\n"
                    "process.on('unhandledRejection', console.error);"
                ),
            },
        ],
        "Modules & Node": [
            {
                "title": "ES modules",
                "code": (
                    "// math.js\n"
                    "export const PI = 3.14;\n"
                    "export default function add(a, b) {\n"
                    "  return a + b;\n"
                    "}\n"
                    "\n"
                    "// app.js\n"
                    "import add, { PI } from './math.js';\n"
                    "import * as math from './math.js';\n"
                    "const { readFile } = await import('node:fs/promises');"
                ),
            },
            {
                "title": "CommonJS",
                "code": (
                    "// math.cjs\n"
                    "exports.add = (a, b) => a + b;\n"
                    "module.exports = { add, PI: 3.14 };\n"
                    "\n"
                    "// app.cjs\n"
                    "const math = require('./math.cjs');\n"
                    "const { add } = require('./math.cjs');"
                ),
            },
            {
                "title": "fs & path",
                "code": (
                    "import fs from 'node:fs/promises';\n"
                    "import path from 'node:path';\n"
                    "import { fileURLToPath } from 'node:url';\n"
                    "\n"
                    "const __dirname = path.dirname(fileURLToPath(import.meta.url));\n"
                    "const text = await fs.readFile('a.txt', 'utf8');\n"
                    "await fs.writeFile('b.txt', 'hi\\n', 'utf8');"
                ),
            },
            {
                "title": "process & npm scripts",
                "code": (
                    "process.argv\n"
                    "process.env.NODE_ENV\n"
                    "process.cwd()\n"
                    "process.exit(1);\n"
                    "\n"
                    "// package.json\n"
                    '// "type": "module"\n'
                    '// "scripts": { "start": "node app.js" }'
                ),
            },
        ],
    },
}
