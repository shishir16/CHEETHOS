REFERENCE = {
    "name": "C / C++",
    "categories": {
        "Variables & Types": [
            {
                "title": "C scalars",
                "code": (
                    "char c = 'A';\n"
                    "int n = 42;\n"
                    "long long big = 1000000LL;\n"
                    "float f = 3.14f;\n"
                    "double d = 3.14159;\n"
                    "unsigned int u = 1u;\n"
                    "size_t len = 0;\n"
                    "bool ok = true;          // <stdbool.h> / C++\n"
                    "const int MAX = 100;"
                ),
            },
            {
                "title": "C++ types & auto",
                "code": (
                    "#include <string>\n"
                    "#include <cstdint>\n"
                    "\n"
                    "std::string name = \"Ada\";\n"
                    "auto count = 0;             // int\n"
                    "auto& ref = count;\n"
                    "decltype(count) other = 1;\n"
                    "int32_t a = 1;\n"
                    "uint64_t b = 2;"
                ),
            },
            {
                "title": "pointers & references",
                "code": (
                    "int x = 10;\n"
                    "int* p = &x;        // pointer to x\n"
                    "*p = 20;            // write via pointer\n"
                    "int& r = x;         // C++ reference\n"
                    "r = 30;\n"
                    "\n"
                    "int* heap = malloc(sizeof(int));  // C\n"
                    "free(heap);\n"
                    "auto* cpp = new int(5);           // C++\n"
                    "delete cpp;"
                ),
            },
            {
                "title": "arrays & strings",
                "code": (
                    "int xs[3] = {1, 2, 3};\n"
                    "char buf[64] = \"hello\";          // C string\n"
                    "\n"
                    "// C++\n"
                    "std::array<int, 3> a{1, 2, 3};\n"
                    "std::vector<int> v{1, 2, 3};\n"
                    "std::string s = \"hello\";\n"
                    "s.size(); s += \"!\";"
                ),
            },
        ],
        "Operators": [
            {
                "title": "Arithmetic & assignment",
                "code": (
                    "a + b, a - b, a * b, a / b, a % b\n"
                    "++a, a++, --a, a--\n"
                    "a += 1; a *= 2;\n"
                    "// integer division truncates toward zero\n"
                    "5 / 2  // 2"
                ),
            },
            {
                "title": "Comparison & logical",
                "code": (
                    "a == b, a != b\n"
                    "a < b, a <= b, a > b, a >= b\n"
                    "a && b, a || b, !a\n"
                    "\n"
                    "// C++20 spaceship\n"
                    "auto cmp = a <=> b;"
                ),
            },
            {
                "title": "Bitwise & memory",
                "code": (
                    "a & b, a | b, a ^ b, ~a\n"
                    "a << n, a >> n\n"
                    "&x          // address-of\n"
                    "*p          // dereference\n"
                    "p->field    // member via pointer\n"
                    "obj.field\n"
                    "sizeof(x)\n"
                    "alignof(T)  // C11 / C++11"
                ),
            },
            {
                "title": "casts",
                "code": (
                    "(int)3.9;                    // C-style\n"
                    "static_cast<int>(3.9);\n"
                    "reinterpret_cast<char*>(p);\n"
                    "const_cast<int*>(cp);\n"
                    "dynamic_cast<Derived*>(base);"
                ),
            },
        ],
        "Control Flow": [
            {
                "title": "if / else / ternary",
                "code": (
                    "if (n > 0) {\n"
                    "  puts(\"positive\");\n"
                    "} else if (n == 0) {\n"
                    "  puts(\"zero\");\n"
                    "} else {\n"
                    "  puts(\"negative\");\n"
                    "}\n"
                    "\n"
                    "const char* label = (n % 2 == 0) ? \"even\" : \"odd\";\n"
                    "\n"
                    "// C++17 init-statement\n"
                    "if (auto it = m.find(k); it != m.end()) { }"
                ),
            },
            {
                "title": "switch",
                "code": (
                    "switch (cmd) {\n"
                    "  case 'q':\n"
                    "  case 'x':\n"
                    "    return 0;\n"
                    "  case 'h':\n"
                    "    help();\n"
                    "    break;\n"
                    "  default:\n"
                    "    puts(\"unknown\");\n"
                    "}"
                ),
            },
            {
                "title": "loops",
                "code": (
                    "for (int i = 0; i < n; ++i) { }\n"
                    "\n"
                    "// C++ range-for\n"
                    "for (const auto& item : items) { }\n"
                    "for (auto& [k, v] : map) { }   // C++17\n"
                    "\n"
                    "while (cond) { }\n"
                    "do { } while (cond);"
                ),
            },
            {
                "title": "break / continue / goto",
                "code": (
                    "for (;;) {\n"
                    "  if (skip) continue;\n"
                    "  if (done) break;\n"
                    "}\n"
                    "\n"
                    "// prefer structured control; goto rare\n"
                    "if (err) goto cleanup;\n"
                    "cleanup:\n"
                    "  free(buf);"
                ),
            },
        ],
        "Functions": [
            {
                "title": "C functions",
                "code": (
                    "int add(int a, int b) {\n"
                    "  return a + b;\n"
                    "}\n"
                    "\n"
                    "void log_msg(const char* msg);\n"
                    "\n"
                    "// static = internal linkage\n"
                    "static int helper(void) { return 1; }\n"
                    "\n"
                    "// function pointer\n"
                    "int (*fp)(int, int) = add;\n"
                    "fp(1, 2);"
                ),
            },
            {
                "title": "C++ defaults & overloads",
                "code": (
                    "int scale(int n, int factor = 2) {\n"
                    "  return n * factor;\n"
                    "}\n"
                    "\n"
                    "void print(int n);\n"
                    "void print(const std::string& s);\n"
                    "\n"
                    "// trailing return\n"
                    "auto mul(int a, int b) -> int { return a * b; }"
                ),
            },
            {
                "title": "references & forwarding",
                "code": (
                    "void incr(int& n) { ++n; }\n"
                    "void show(const std::string& s);\n"
                    "\n"
                    "template <typename T>\n"
                    "void f(T&& x) {\n"
                    "  g(std::forward<T>(x));\n"
                    "}"
                ),
            },
            {
                "title": "lambdas (C++)",
                "code": (
                    "auto square = [](int x) { return x * x; };\n"
                    "\n"
                    "int factor = 2;\n"
                    "auto scale = [factor](int x) { return x * factor; };\n"
                    "auto mut = [&factor](int x) { factor += x; };\n"
                    "\n"
                    "std::sort(v.begin(), v.end(),\n"
                    "          [](int a, int b) { return a > b; });"
                ),
            },
        ],
        "Structs & Classes": [
            {
                "title": "C struct",
                "code": (
                    "typedef struct Point {\n"
                    "  int x;\n"
                    "  int y;\n"
                    "} Point;\n"
                    "\n"
                    "Point p = {.x = 1, .y = 2};  // C99 designated\n"
                    "p.x = 3;\n"
                    "\n"
                    "Point* heap = malloc(sizeof *heap);"
                ),
            },
            {
                "title": "C++ class",
                "code": (
                    "class Point {\n"
                    " public:\n"
                    "  Point(int x, int y) : x_(x), y_(y) {}\n"
                    "  int x() const { return x_; }\n"
                    "  int y() const { return y_; }\n"
                    "  double dist() const;\n"
                    "\n"
                    " private:\n"
                    "  int x_;\n"
                    "  int y_;\n"
                    "};"
                ),
            },
            {
                "title": "inheritance & virtual",
                "code": (
                    "class Animal {\n"
                    " public:\n"
                    "  virtual ~Animal() = default;\n"
                    "  virtual std::string speak() const = 0;\n"
                    "};\n"
                    "\n"
                    "class Dog : public Animal {\n"
                    " public:\n"
                    "  explicit Dog(std::string name) : name_(std::move(name)) {}\n"
                    "  std::string speak() const override {\n"
                    "    return name_ + \": woof\";\n"
                    "  }\n"
                    " private:\n"
                    "  std::string name_;\n"
                    "};"
                ),
            },
            {
                "title": "special members & RAII",
                "code": (
                    "class Buffer {\n"
                    " public:\n"
                    "  explicit Buffer(size_t n) : data_(new char[n]), n_(n) {}\n"
                    "  ~Buffer() { delete[] data_; }\n"
                    "\n"
                    "  Buffer(const Buffer&) = delete;\n"
                    "  Buffer& operator=(const Buffer&) = delete;\n"
                    "\n"
                    "  Buffer(Buffer&& o) noexcept\n"
                    "      : data_(o.data_), n_(o.n_) {\n"
                    "    o.data_ = nullptr;\n"
                    "  }\n"
                    " private:\n"
                    "  char* data_;\n"
                    "  size_t n_;\n"
                    "};"
                ),
            },
        ],
        "Collections (C++)": [
            {
                "title": "vector & array",
                "code": (
                    "#include <vector>\n"
                    "#include <array>\n"
                    "\n"
                    "std::vector<int> v{1, 2, 3};\n"
                    "v.push_back(4);\n"
                    "v.pop_back();\n"
                    "v.size(); v.empty();\n"
                    "v[0]; v.at(1);\n"
                    "\n"
                    "std::array<int, 3> a{1, 2, 3};"
                ),
            },
            {
                "title": "map / unordered_map / set",
                "code": (
                    "#include <map>\n"
                    "#include <unordered_map>\n"
                    "#include <set>\n"
                    "\n"
                    "std::map<std::string, int> m{{\"a\", 1}};\n"
                    "m[\"b\"] = 2;\n"
                    "m.contains(\"a\");              // C++20\n"
                    "\n"
                    "std::unordered_map<int, int> h;\n"
                    "std::set<int> s{1, 2, 3};"
                ),
            },
            {
                "title": "algorithms & ranges",
                "code": (
                    "#include <algorithm>\n"
                    "#include <numeric>\n"
                    "\n"
                    "std::sort(v.begin(), v.end());\n"
                    "std::find(v.begin(), v.end(), 3);\n"
                    "std::accumulate(v.begin(), v.end(), 0);\n"
                    "\n"
                    "// C++20 ranges\n"
                    "// std::ranges::sort(v);"
                ),
            },
            {
                "title": "smart pointers",
                "code": (
                    "#include <memory>\n"
                    "\n"
                    "auto p = std::make_unique<int>(42);\n"
                    "auto s = std::make_shared<Point>(1, 2);\n"
                    "std::weak_ptr<Point> w = s;\n"
                    "\n"
                    "// prefer unique_ptr; share only when needed"
                ),
            },
        ],
        "Error Handling": [
            {
                "title": "C error codes",
                "code": (
                    "#include <errno.h>\n"
                    "#include <string.h>\n"
                    "\n"
                    "FILE* f = fopen(\"a.txt\", \"r\");\n"
                    "if (!f) {\n"
                    "  perror(\"fopen\");\n"
                    "  return 1;\n"
                    "}\n"
                    "fclose(f);"
                ),
            },
            {
                "title": "C++ exceptions",
                "code": (
                    "try {\n"
                    "  auto n = std::stoi(text);\n"
                    "} catch (const std::invalid_argument& e) {\n"
                    "  std::cerr << e.what() << '\\n';\n"
                    "} catch (const std::exception& e) {\n"
                    "  std::cerr << e.what() << '\\n';\n"
                    "} catch (...) {\n"
                    "  std::cerr << \"unknown\\n\";\n"
                    "}"
                ),
            },
            {
                "title": "throw & custom",
                "code": (
                    "class AppError : public std::runtime_error {\n"
                    " public:\n"
                    "  using std::runtime_error::runtime_error;\n"
                    "};\n"
                    "\n"
                    "void load(const std::string& path) {\n"
                    "  if (path.empty()) {\n"
                    "    throw AppError(\"path required\");\n"
                    "  }\n"
                    "}"
                ),
            },
            {
                "title": "optional / expected ideas",
                "code": (
                    "#include <optional>\n"
                    "\n"
                    "std::optional<int> parse(const std::string& s) {\n"
                    "  try { return std::stoi(s); }\n"
                    "  catch (...) { return std::nullopt; }\n"
                    "}\n"
                    "\n"
                    "if (auto n = parse(text)) {\n"
                    "  use(*n);\n"
                    "}"
                ),
            },
        ],
        "Modules & I/O": [
            {
                "title": "headers & includes",
                "code": (
                    "// C\n"
                    "#include <stdio.h>\n"
                    "#include <stdlib.h>\n"
                    "#include \"myheader.h\"\n"
                    "\n"
                    "// C++\n"
                    "#include <iostream>\n"
                    "#include <vector>\n"
                    "#include \"point.hpp\"\n"
                    "\n"
                    "#pragma once                 // common include guard\n"
                    "// or: #ifndef FOO_H / #define FOO_H / #endif"
                ),
            },
            {
                "title": "C file I/O",
                "code": (
                    "FILE* f = fopen(\"a.txt\", \"r\");\n"
                    "char line[256];\n"
                    "while (fgets(line, sizeof line, f)) {\n"
                    "  fputs(line, stdout);\n"
                    "}\n"
                    "fclose(f);\n"
                    "\n"
                    "fprintf(stderr, \"err %d\\n\", code);"
                ),
            },
            {
                "title": "C++ streams",
                "code": (
                    "#include <iostream>\n"
                    "#include <fstream>\n"
                    "#include <sstream>\n"
                    "\n"
                    "std::cout << \"hello \" << 42 << '\\n';\n"
                    "std::cerr << \"error\\n\";\n"
                    "\n"
                    "std::ifstream in(\"a.txt\");\n"
                    "std::string line;\n"
                    "while (std::getline(in, line)) {\n"
                    "  std::cout << line << '\\n';\n"
                    "}"
                ),
            },
            {
                "title": "namespaces & using",
                "code": (
                    "namespace app {\n"
                    "inline int version() { return 1; }\n"
                    "}\n"
                    "\n"
                    "using app::version;\n"
                    "using namespace std;   // avoid in headers\n"
                    "\n"
                    "namespace fs = std::filesystem;"
                ),
            },
        ],
    },
}
