REFERENCE = {
    "name": "Java",
    "categories": {
        "Variables & Types": [
            {
                "title": "Primitives & wrappers",
                "code": (
                    "byte b = 1;\n"
                    "short s = 2;\n"
                    "int n = 42;\n"
                    "long big = 1_000_000L;\n"
                    "float f = 3.14f;\n"
                    "double d = 3.14159;\n"
                    "char c = 'A';\n"
                    "boolean ok = true;\n"
                    "\n"
                    "Integer boxed = n;       // autobox\n"
                    "int unboxed = boxed;     // unbox\n"
                    "String name = \"Ada\";"
                ),
            },
            {
                "title": "var & final",
                "code": (
                    "var list = new ArrayList<String>();  // Java 10+\n"
                    "final int MAX = 100;\n"
                    "final var path = Path.of(\"a.txt\");\n"
                    "\n"
                    "// record (Java 16+)\n"
                    "record Point(int x, int y) {}"
                ),
            },
            {
                "title": "casts & conversion",
                "code": (
                    "int n = (int) 3.9;          // 3\n"
                    "double d = n;\n"
                    "String s = String.valueOf(n);\n"
                    "int parsed = Integer.parseInt(\"42\");\n"
                    "long from = Long.parseLong(\"99\");\n"
                    "boolean b = Boolean.parseBoolean(\"true\");"
                ),
            },
            {
                "title": "strings",
                "code": (
                    "String a = \"hello\";\n"
                    "a.length();\n"
                    "a.substring(0, 2);\n"
                    "a.equalsIgnoreCase(\"HELLO\");\n"
                    "a.contains(\"ll\");\n"
                    "a.split(\",\");\n"
                    "\"%s %d\".formatted(name, n);   // Java 15+\n"
                    "String.format(\"%s %d\", name, n);"
                ),
            },
        ],
        "Operators": [
            {
                "title": "Arithmetic",
                "code": (
                    "a + b, a - b, a * b, a / b, a % b\n"
                    "++a, a++, --a, a--\n"
                    "a += 1; a *= 2;\n"
                    "// integer division truncates toward zero\n"
                    "5 / 2   // 2"
                ),
            },
            {
                "title": "Comparison & logical",
                "code": (
                    "a == b, a != b\n"
                    "a < b, a <= b, a > b, a >= b\n"
                    "a && b, a || b, !a\n"
                    "\n"
                    "// reference equality vs content\n"
                    "s1 == s2           // same object?\n"
                    "s1.equals(s2)      // same content?\n"
                    "Objects.equals(a, b)"
                ),
            },
            {
                "title": "Bitwise & other",
                "code": (
                    "a & b, a | b, a ^ b, ~a\n"
                    "a << n, a >> n, a >>> n\n"
                    "obj instanceof String\n"
                    "// pattern matching (Java 16+)\n"
                    "if (obj instanceof String s) {\n"
                    "  System.out.println(s.length());\n"
                    "}"
                ),
            },
        ],
        "Control Flow": [
            {
                "title": "if / else / ternary",
                "code": (
                    "if (n > 0) {\n"
                    "  System.out.println(\"positive\");\n"
                    "} else if (n == 0) {\n"
                    "  System.out.println(\"zero\");\n"
                    "} else {\n"
                    "  System.out.println(\"negative\");\n"
                    "}\n"
                    "\n"
                    "String label = (n % 2 == 0) ? \"even\" : \"odd\";"
                ),
            },
            {
                "title": "switch (classic & modern)",
                "code": (
                    "switch (cmd) {\n"
                    "  case \"quit\", \"exit\" -> System.exit(0);\n"
                    "  case \"help\" -> showHelp();\n"
                    "  default -> System.out.println(\"unknown\");\n"
                    "}\n"
                    "\n"
                    "int days = switch (month) {\n"
                    "  case 1, 3, 5, 7, 8, 10, 12 -> 31;\n"
                    "  case 4, 6, 9, 11 -> 30;\n"
                    "  case 2 -> 28;\n"
                    "  default -> throw new IllegalArgumentException();\n"
                    "};"
                ),
            },
            {
                "title": "loops",
                "code": (
                    "for (int i = 0; i < n; i++) { }\n"
                    "\n"
                    "for (String item : items) { }\n"
                    "\n"
                    "while (cond) { }\n"
                    "do { } while (cond);\n"
                    "\n"
                    "IntStream.range(0, n).forEach(System.out::println);"
                ),
            },
            {
                "title": "break / continue / labels",
                "code": (
                    "outer:\n"
                    "for (int[] row : grid) {\n"
                    "  for (int cell : row) {\n"
                    "    if (cell == 0) continue;\n"
                    "    if (cell < 0) break outer;\n"
                    "    use(cell);\n"
                    "  }\n"
                    "}"
                ),
            },
        ],
        "Methods & Functions": [
            {
                "title": "method basics",
                "code": (
                    "public static int add(int a, int b) {\n"
                    "  return a + b;\n"
                    "}\n"
                    "\n"
                    "private void log(String msg) {\n"
                    "  System.out.println(msg);\n"
                    "}\n"
                    "\n"
                    "// varargs\n"
                    "static int sum(int... nums) {\n"
                    "  int t = 0;\n"
                    "  for (int n : nums) t += n;\n"
                    "  return t;\n"
                    "}"
                ),
            },
            {
                "title": "overloading & overrides",
                "code": (
                    "void print(int n) { }\n"
                    "void print(String s) { }\n"
                    "\n"
                    "@Override\n"
                    "public String toString() {\n"
                    "  return \"Point(\" + x + \", \" + y + \")\";\n"
                    "}"
                ),
            },
            {
                "title": "lambdas & method refs",
                "code": (
                    "Function<Integer, Integer> sq = x -> x * x;\n"
                    "Comparator<String> cmp = String::compareToIgnoreCase;\n"
                    "list.forEach(System.out::println);\n"
                    "list.sort(Comparator.comparing(User::name));\n"
                    "\n"
                    "Predicate<Integer> pos = n -> n > 0;\n"
                    "Supplier<List<String>> make = ArrayList::new;"
                ),
            },
            {
                "title": "generics",
                "code": (
                    "public static <T> T first(List<T> list) {\n"
                    "  return list.isEmpty() ? null : list.get(0);\n"
                    "}\n"
                    "\n"
                    "class Box<T> {\n"
                    "  private T value;\n"
                    "  void set(T v) { value = v; }\n"
                    "  T get() { return value; }\n"
                    "}\n"
                    "\n"
                    "List<? extends Number> nums;"
                ),
            },
        ],
        "Classes & OOP": [
            {
                "title": "class anatomy",
                "code": (
                    "public class Point {\n"
                    "  private final int x;\n"
                    "  private final int y;\n"
                    "\n"
                    "  public Point(int x, int y) {\n"
                    "    this.x = x;\n"
                    "    this.y = y;\n"
                    "  }\n"
                    "\n"
                    "  public int x() { return x; }\n"
                    "  public int y() { return y; }\n"
                    "}"
                ),
            },
            {
                "title": "inheritance & interfaces",
                "code": (
                    "abstract class Animal {\n"
                    "  abstract String speak();\n"
                    "}\n"
                    "\n"
                    "interface Named {\n"
                    "  String name();\n"
                    "  default String label() {\n"
                    "    return name();\n"
                    "  }\n"
                    "}\n"
                    "\n"
                    "class Dog extends Animal implements Named {\n"
                    "  private final String name;\n"
                    "  Dog(String name) { this.name = name; }\n"
                    "  public String name() { return name; }\n"
                    "  String speak() { return name + \": woof\"; }\n"
                    "}"
                ),
            },
            {
                "title": "access & static",
                "code": (
                    "// public, protected, package-private, private\n"
                    "public static final String APP = \"cheethos\";\n"
                    "\n"
                    "static class Helper { }     // nested static\n"
                    "class Inner { }             // needs outer instance\n"
                    "\n"
                    "enum Status { READY, BUSY, DONE }"
                ),
            },
            {
                "title": "equals / hashCode / record",
                "code": (
                    "record User(String name, int age) {}\n"
                    "\n"
                    "// classic\n"
                    "@Override\n"
                    "public boolean equals(Object o) {\n"
                    "  if (this == o) return true;\n"
                    "  if (!(o instanceof Point p)) return false;\n"
                    "  return x == p.x && y == p.y;\n"
                    "}\n"
                    "\n"
                    "@Override\n"
                    "public int hashCode() {\n"
                    "  return Objects.hash(x, y);\n"
                    "}"
                ),
            },
        ],
        "Collections": [
            {
                "title": "List",
                "code": (
                    "List<String> xs = new ArrayList<>();\n"
                    "xs.add(\"a\");\n"
                    "xs.add(0, \"z\");\n"
                    "xs.get(0);\n"
                    "xs.remove(\"a\");\n"
                    "xs.size();\n"
                    "xs.contains(\"z\");\n"
                    "List.of(1, 2, 3);           // immutable\n"
                    "xs.stream().map(String::toUpperCase).toList();"
                ),
            },
            {
                "title": "Map & Set",
                "code": (
                    "Map<String, Integer> m = new HashMap<>();\n"
                    "m.put(\"a\", 1);\n"
                    "m.getOrDefault(\"z\", 0);\n"
                    "m.containsKey(\"a\");\n"
                    "m.forEach((k, v) -> System.out.println(k + v));\n"
                    "\n"
                    "Set<Integer> s = new HashSet<>(List.of(1, 2, 2));\n"
                    "Set.of(1, 2, 3);"
                ),
            },
            {
                "title": "streams",
                "code": (
                    "list.stream()\n"
                    "    .filter(n -> n > 0)\n"
                    "    .map(n -> n * 2)\n"
                    "    .sorted()\n"
                    "    .distinct()\n"
                    "    .collect(Collectors.toList());\n"
                    "\n"
                    "list.stream().reduce(0, Integer::sum);\n"
                    "list.stream().anyMatch(n -> n < 0);"
                ),
            },
            {
                "title": "Optional",
                "code": (
                    "Optional<String> maybe = Optional.ofNullable(name);\n"
                    "String v = maybe.orElse(\"anon\");\n"
                    "maybe.ifPresent(System.out::println);\n"
                    "maybe.map(String::toUpperCase)\n"
                    "     .orElseThrow(() -> new IllegalStateException());"
                ),
            },
        ],
        "Error Handling": [
            {
                "title": "try / catch / finally",
                "code": (
                    "try {\n"
                    "  int n = Integer.parseInt(text);\n"
                    "} catch (NumberFormatException e) {\n"
                    "  System.err.println(e.getMessage());\n"
                    "} catch (Exception e) {\n"
                    "  throw new RuntimeException(e);\n"
                    "} finally {\n"
                    "  cleanup();\n"
                    "}"
                ),
            },
            {
                "title": "try-with-resources",
                "code": (
                    "try (var in = Files.newBufferedReader(path);\n"
                    "     var out = Files.newBufferedWriter(outPath)) {\n"
                    "  String line;\n"
                    "  while ((line = in.readLine()) != null) {\n"
                    "    out.write(line);\n"
                    "    out.newLine();\n"
                    "  }\n"
                    "}"
                ),
            },
            {
                "title": "custom exceptions",
                "code": (
                    "class AppException extends Exception {\n"
                    "  AppException(String msg) { super(msg); }\n"
                    "}\n"
                    "\n"
                    "void load(String path) throws AppException {\n"
                    "  if (path == null || path.isBlank()) {\n"
                    "    throw new AppException(\"path required\");\n"
                    "  }\n"
                    "}"
                ),
            },
        ],
        "Packages & I/O": [
            {
                "title": "packages & imports",
                "code": (
                    "package com.example.app;\n"
                    "\n"
                    "import java.util.List;\n"
                    "import java.util.ArrayList;\n"
                    "import static java.lang.Math.PI;\n"
                    "\n"
                    "public class Main {\n"
                    "  public static void main(String[] args) {\n"
                    "    System.out.println(PI);\n"
                    "  }\n"
                    "}"
                ),
            },
            {
                "title": "files (NIO.2)",
                "code": (
                    "Path path = Path.of(\"a.txt\");\n"
                    "String text = Files.readString(path);\n"
                    "Files.writeString(Path.of(\"b.txt\"), \"hi\\n\");\n"
                    "List<String> lines = Files.readAllLines(path);\n"
                    "Files.exists(path);\n"
                    "Files.createDirectories(Path.of(\"out\"));"
                ),
            },
            {
                "title": "console & scanner",
                "code": (
                    "System.out.println(\"hello\");\n"
                    "System.err.println(\"error\");\n"
                    "\n"
                    "try (Scanner sc = new Scanner(System.in)) {\n"
                    "  String line = sc.nextLine();\n"
                    "  int n = sc.nextInt();\n"
                    "}"
                ),
            },
        ],
    },
}
