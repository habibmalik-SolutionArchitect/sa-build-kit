from kit import *
import json

M = json.load(open(CAP + 'measure2.json'))
from decimal import Decimal as _D, ROUND_HALF_UP as _HU
def r2(x):
    """Two decimal places, half up from the decimal text, so 0.295 shows as 0.30 everywhere."""
    return str(_D(repr(x)).quantize(_D('0.01'), rounding=_HU))

_npm = open(CAP + 'c06_npm_tree.txt').read().rstrip('\n').split('\n')
_i2 = next(i for i, l in enumerate(_npm) if l.startswith('$ npm ls --all --parseable'))
NPM_TREE = len([l for l in _npm[1:_i2] if l.strip()])
NPM_SHOWN = '\n'.join(_npm[:13] + _npm[_i2:])

def g(k, f):
    return M['hello-' + k][f]

S01 = []
A = S01.append

# ---------------------------------------------------------------- lab intro
A('''<h3 id="c-lab">The lab used on this page</h3>
<p>Every capture on this page comes from one small lab. The same tiny service, called <em>hello meter reading</em>, was written four times, once in each of the four ecosystems an architect meets most often in UK organisations: Python, Java, C# and TypeScript. Each copy answers one web request, an HTTP GET for the path <code>/readings/latest</code> (P01-T12), with the latest meter reading for account 40012345 of Ribble Vale Water (RVW), the fictional north-west water company this curriculum designs for. The reading is 472,345 litres, shown as 472.345 cubic metres (m³), the figure used in P01-T15 and fixed in RVW's meter-reading data model for this phase.</p>
<p>Each copy was packaged as a container image (P01-T04) from the official image for its language, run on Docker Engine 29.10.1 with one CPU (one processor core, P01-T01) and 512 MiB (mebibytes, P01-T02) of memory, and measured: how big the image is, how long it takes from <code>docker run</code> to the first answer, how much memory it holds, and how many libraries it pulled in. The four copies do the same work, so every difference you see below comes from the language and its runtime, not from the program.</p>
''')

# ---------------------------------------------------------------- source to CPU
A('''<h3 id="c-source">From source code to something a CPU can run</h3>
<p>A <dfn class="term">program</dfn> is a set of instructions for a computer. People write it as <dfn class="term">source code</dfn>: text in a <dfn class="term">programming language</dfn> such as Python or Java, with words and symbols chosen to be readable by people. A CPU cannot read that text. As P01-T01 showed, a CPU executes <dfn class="term">machine code</dfn>: numbered instructions in the format of its processor family, such as x86-64 or Arm. Something has to turn the text into machine code, and when and how that happens is the first thing that separates one language from another.</p>
<p>There are two classic answers. A <dfn class="term">compiler</dfn> is a program that translates the whole source code into another form before the program runs; translating ahead like this is <dfn class="term">ahead-of-time (AOT) compilation</dfn>, and its output is a file you ship and run, called a <dfn class="term">build artefact</dfn>. An <dfn class="term">interpreter</dfn> is a program that reads the code and carries out each step itself while the program runs, so no machine code for your program is ever written out. Compiled code starts fast and runs fast but must be rebuilt for each processor family and operating system. Interpreted code runs anywhere the interpreter runs, at the price of the interpreter's overhead on every step.</p>
<p>None of the four ecosystems on this page uses either answer in its pure form. Each compiles source code into <dfn class="term">bytecode</dfn>: compact instructions for an imaginary, idealised processor, called a <dfn class="term">virtual machine</dfn> (no relation to the virtual machines of P01-T04, which imitate real hardware). A program called the <dfn class="term">runtime</dfn> then executes the bytecode on the real machine. Most runtimes also contain a <dfn class="term">just-in-time (JIT) compiler</dfn>, which watches the program run, finds the code that runs most often, and compiles that code to machine code while the program is running. JIT compilation is why these programs get faster after they start: the first requests run slowly, interpreted or lightly compiled, and later ones run as optimised machine code. That early slow period is called <dfn class="term">warm-up</dfn>.</p>
<p>The diagram below names each ecosystem's tools, which the next sections explain in turn: <code>javac</code>, <code>dotnet build</code> and <code>tsc</code> are the compilers for Java, C# and TypeScript; the JVM (Java Virtual Machine), the .NET runtime, CPython and Node.js are the runtimes; IL is .NET's name for its bytecode; and V8 is the JavaScript engine inside Node.js.</p>
<figure class="diagram" id="dg-paths">
<svg viewBox="0 0 980 330" role="img" aria-labelledby="dgp-t dgp-d"><title id="dgp-t">Four paths from source code to the CPU</title><desc id="dgp-d">Java and C# are compiled before deployment to bytecode, which their runtime turns into machine code with a JIT compiler. Python compiles to bytecode when the program starts, and the CPython interpreter runs it. TypeScript is turned into JavaScript before deployment, and Node.js compiles JavaScript to bytecode and machine code while running.</desc>
<text class="svg-tm" x="230" y="22">before deployment (build)</text><text class="svg-tm" x="660" y="22">while the program runs (runtime)</text>
<path class="svg-line" d="M490 10 V320" stroke-dasharray="4 4"/>
<rect class="svg-box" x="10" y="40" width="130" height="50" rx="10"/><text class="svg-tb" x="24" y="70">Java source</text>
<rect class="svg-acc" x="200" y="40" width="200" height="50" rx="10"/><text class="svg-t" x="214" y="62">javac (compiler)</text><text class="svg-tm" x="214" y="80">→ .class bytecode in a .jar</text>
<rect class="svg-alt" x="560" y="40" width="250" height="50" rx="10"/><text class="svg-t" x="574" y="62">JVM: interpreter + JIT</text><text class="svg-tm" x="574" y="80">hot code → machine code</text>
<rect class="svg-box" x="10" y="115" width="130" height="50" rx="10"/><text class="svg-tb" x="24" y="145">C# source</text>
<rect class="svg-acc" x="200" y="115" width="200" height="50" rx="10"/><text class="svg-t" x="214" y="137">dotnet build (compiler)</text><text class="svg-tm" x="214" y="155">→ IL bytecode in a .dll</text>
<rect class="svg-alt" x="560" y="115" width="250" height="50" rx="10"/><text class="svg-t" x="574" y="137">.NET runtime: JIT</text><text class="svg-tm" x="574" y="155">method by method → machine code</text>
<rect class="svg-box" x="10" y="190" width="130" height="50" rx="10"/><text class="svg-tb" x="24" y="220">Python source</text>
<rect class="svg-box" x="200" y="190" width="200" height="50" rx="10"/><text class="svg-tm" x="214" y="212">no build step:</text><text class="svg-tm" x="214" y="230">the .py files are shipped</text>
<rect class="svg-alt" x="560" y="190" width="250" height="50" rx="10"/><text class="svg-t" x="574" y="212">CPython: compile + interpret</text><text class="svg-tm" x="574" y="230">.py → bytecode (.pyc) → run</text>
<rect class="svg-box" x="10" y="265" width="130" height="50" rx="10"/><text class="svg-tb" x="24" y="295">TypeScript</text>
<rect class="svg-acc" x="200" y="265" width="200" height="50" rx="10"/><text class="svg-t" x="214" y="287">tsc (type check)</text><text class="svg-tm" x="214" y="305">→ JavaScript, types removed</text>
<rect class="svg-alt" x="560" y="265" width="250" height="50" rx="10"/><text class="svg-t" x="574" y="287">Node.js (V8): JIT</text><text class="svg-tm" x="574" y="305">JavaScript → bytecode → machine</text>
<path class="svg-line" d="M140 65 H198"/><path class="svg-line" d="M400 65 H558"/><path class="svg-line" d="M140 140 H198"/><path class="svg-line" d="M400 140 H558"/>
<path class="svg-line" d="M140 215 H198"/><path class="svg-line" d="M400 215 H558"/><path class="svg-line" d="M140 290 H198"/><path class="svg-line" d="M400 290 H558"/>
<rect class="svg-box" x="850" y="140" width="120" height="70" rx="10"/><text class="svg-tb" x="866" y="172">CPU</text><text class="svg-tm" x="866" y="192">machine code</text>
<path class="svg-line" d="M810 65 C 835 65, 835 160, 848 165"/><path class="svg-line" d="M810 140 H848"/><path class="svg-line" d="M810 215 H848"/><path class="svg-line" d="M810 290 C 835 290, 835 195, 848 190"/>
</svg>
<figcaption>Where translation happens for each ecosystem. Everything left of the dashed line is done once by a build; everything right of it is done every time the program starts, which is why start-up time differs so much between them.</figcaption>
</figure>
''')

A('''<h4 id="c-java-bytecode">Java's bytecode, seen for real</h4>
<p>The two captures below take one small function, which turns litres into the m³ text customers see, and show what each toolchain makes of it. The <dfn class="term">JDK</dfn> (Java Development Kit) is the set of tools for building Java programs; the <dfn class="term">JRE</dfn> (Java Runtime Environment) is the smaller set needed only to run them. The captures use Eclipse Temurin, a free build of both, described under <a href="#c-runtimes">Runtimes and ecosystems</a>. <code>javac</code> is the JDK's compiler, and <code>javap -c</code> is its disassembler: it prints a <code>.class</code> file's bytecode as readable instructions. <code>od -A x -t x1 -N 8</code> prints a file's first 8 bytes in hexadecimal (P01-T02).</p>
''' + block('javac and javap · eclipse-temurin:25-jdk (Temurin 25.0.5.1) · real capture, 15 Dec 2026', 'shell',
            cap('c01_java.txt', marks={'Reading.class': 1, 'ca fe ba be': 2, 'lload_0': 3, 'invokestatic  #11': 4,
                                      'makeConcatWithConstants': 5})) +
  mtable([
      (1, '<code>Reading.class</code>', 'The compiler\'s output: one <code>.class</code> file per class, holding bytecode, not machine code. It runs unchanged on any processor that has a Java runtime'),
      (2, '<code>ca fe ba be … 00 45</code>', 'Every class file starts with the bytes <code>CAFEBABE</code>. The last two bytes, hexadecimal 45 (decimal 69), are the class-file version for Java 25: an older runtime refuses to load it with an <code>UnsupportedClassVersionError</code>'),
      (3, '<code>lload_0</code>, <code>ldiv</code>', 'Bytecode instructions for a stack machine: load the <code>long</code> argument, load 1000, divide. Nothing here names an x86 or Arm instruction'),
      (4, '<code>invokestatic … Long.valueOf</code>', 'A call into the Java standard library, named by class and method. The runtime finds and links it when the code first runs'),
      (5, '<code>invokedynamic … makeConcatWithConstants</code>', 'String joining is left to the runtime to decide at run time: the class file says what, the JVM decides how. This is typical of how much work Java defers to the runtime'),
  ]))

A('''<h4 id="c-python-bytecode">Python compiles too</h4>
<p>Python has no build step that you run, so it is often called interpreted, and that is only half true. When CPython, the standard Python runtime, loads a <code>.py</code> file, it first compiles it to bytecode, then its interpreter runs that bytecode. The <code>dis</code> module, from Python's standard library, disassembles a function so you can see the bytecode.</p>
''' + block('Python bytecode · python:3.15-slim (Python 3.15.3) · real capture, 15 Dec 2026', 'shell',
            cap('c02_python.txt', marks={'$ python -c': 1, 'BINARY_OP                2': 2, 'FORMAT_WITH_SPEC': 3,
                                        'cpython-315.pyc': 4})) +
  mtable([
      (1, '<code>import dis, reading</code>', 'Importing the module runs it, so <code>472.345</code> is printed again before the disassembly. Importing a Python module executes its top-level code'),
      (2, '<code>BINARY_OP 2 (//)</code>', 'Integer division of the litres by 1000. Each line is one bytecode instruction for CPython\'s virtual machine, executed one at a time by its interpreter loop'),
      (3, '<code>FORMAT_WITH_SPEC</code>', 'The <code>:03d</code> padding from the f-string, done by one instruction'),
      (4, '<code>reading.cpython-315.pyc</code>', 'The cached bytecode, written to <code>__pycache__</code> on import so the next start can skip compiling. The name carries the interpreter version: a <code>.pyc</code> from Python 3.15 is ignored by 3.14'),
  ]) +
'''<p>The difference that matters for an architect is not compiled against interpreted; it is <em>when</em> the expensive work happens. Java and C# move type checking and most of the translation into a build that runs once on a build server. Python does its compiling on every start (helped by the <code>.pyc</code> cache) and does its type checking not at all unless a separate tool is used (P02-T04, P02-T07). TypeScript is checked at build time and then runs as JavaScript, with every type removed.</p>
''')

# ---------------------------------------------------------------- runtimes and ecosystems
A('''<h3 id="c-runtimes">Runtimes and ecosystems</h3>
<p>A language is only the grammar. What a team actually adopts is an <dfn class="term">ecosystem</dfn>: the language, its runtime, its <dfn class="term">standard library</dfn> (the code that ships with the runtime, for files, text, networking and dates), its build tools, its shared libraries, and the people who know them. The four ecosystems below cover most of what RVW and similar organisations run.</p>
<ul>
<li><strong>Python and CPython.</strong> Python is a general-purpose language with a reputation for being quick to write and easy to read. CPython is the standard runtime, written in the C language; a variant called PyPy exists but is rare in production. Python dominates data work, automation and AI, and is the language this phase uses from P02-T04 onwards. CPython runs Python code in one thread at a time, because of a lock inside the interpreter called the <dfn class="term">global interpreter lock (GIL)</dfn>; a separately built free-threaded CPython without it has been supported since Python 3.14 but is not yet the default. CPython 3.15 also includes an experimental JIT compiler, switched off by default. Python versions are supported for five years: 3.15, released on 9 October 2026, until October 2031.</li>
<li><strong>Java and the JVM.</strong> Java is a statically typed language, meaning every variable's type is fixed and checked when the code is compiled. It runs on the <dfn class="term">Java Virtual Machine (JVM)</dfn>, which also runs other languages such as Kotlin and Scala. Many companies build the JVM from the open-source Java code base, OpenJDK; the free build used here is Eclipse Temurin from the Adoptium project. Oracle's own build, Oracle JDK, is free for production use only under its current no-fee licence (Java 25 until September 2028); older Oracle JDK lines, such as 8, 11, and 17 and 21 updates after their free period, need a paid subscription for commercial use (Section 07). A new Java release appears every six months, and every two years one becomes a <dfn class="term">long-term support (LTS)</dfn> release, maintained for years rather than months: Java 25, from September 2025, is the current LTS, while Java 27 is the newer non-LTS release. Java runs a large share of enterprise back-office software, including much of what SAP (the German enterprise software company, P11-T01), banks and utilities' suppliers ship.</li>
<li><strong>C# and .NET.</strong> C# (said "C sharp") is Microsoft's statically typed language, similar to Java in shape. It runs on <dfn class="term">.NET</dfn>, Microsoft's free, open-source, cross-platform runtime; its bytecode is called <dfn class="term">intermediate language (IL)</dfn>. A new .NET ships every November: even-numbered releases are LTS with three years' support, odd-numbered ones are standard-term support (STS) with two. .NET 10 is the current LTS and .NET 11 (November 2026) the current STS; both are supported until November 2028, while .NET 8 and .NET 9 went out of support on 10 November 2026. The older Windows-only <dfn class="term">.NET Framework</dfn> (last version 4.8.1) is a different runtime, still common in inherited applications (Section 11).</li>
<li><strong>JavaScript, TypeScript and Node.js.</strong> JavaScript is the language every web browser runs. <dfn class="term">Node.js</dfn> is a runtime that runs JavaScript outside the browser, on servers, using the V8 engine from Google's Chrome. <dfn class="term">TypeScript</dfn> is JavaScript with type annotations added; its compiler, <code>tsc</code>, checks the types and then writes plain JavaScript with the types removed. Node.js runs a program's JavaScript on one main thread and handles many connections by never waiting: slow work such as network calls is started and the thread moves on, picking the result up later. This is called an <dfn class="term">event loop</dfn>. Node.js 26 has been the Active LTS release since 28 October 2026 and is supported until April 2029.</li>
</ul>
<p>The register (<code>volatile_facts.html</code>) holds the version and support dates above, checked on 15 December 2026. They move every few months, so an architecture document should cite the date it checked them, not copy them as permanent facts.</p>
''')

A('''<h4 id="c-shared">What actually ships: the .NET shared framework</h4>
<p>The .NET build of hello meter reading was made with the .NET <dfn class="term">SDK</dfn> (software development kit: the compiler and build tools, in the image <code>mcr.microsoft.com/dotnet/sdk:10.0</code>) and published with <code>dotnet publish</code>, the .NET command that compiles a project and gathers everything needed to run it. Its output shows a design choice that the other three ecosystems do not make in the same way.</p>
''' + block('.NET publish output in the hello-dotnet image (mcr.microsoft.com/dotnet/aspnet:10.0) · real capture, 15 Dec 2026', 'shell',
            cap('c03_dotnet_publish.txt', marks={'HelloMeter.dll': 1, '"Microsoft.AspNetCore.App"': 2,
                                               '"System.GC.Server": true': 3, 'Microsoft.AspNetCore.App 10.0.16': 4})) +
  mtable([
      (1, '<code>HelloMeter.dll</code>', 'The program: IL bytecode in a <code>.dll</code> file, even on Linux. <code>HelloMeter</code> without an extension is a small launcher; <code>.deps.json</code> lists dependencies; <code>.pdb</code> holds debugging symbols'),
      (2, '<code>Microsoft.AspNetCore.App</code>', 'The program asks for two <dfn class="term">shared frameworks</dfn>, sets of libraries installed with the runtime rather than shipped with each program: the base .NET libraries and ASP.NET Core, Microsoft\'s web framework'),
      (3, '<code>System.GC.Server: true</code>', 'ASP.NET Core turns on the server garbage collector by default, which favours throughput and uses more memory than the workstation collector. With one CPU, as in this lab, .NET uses the workstation collector whatever this says. Garbage collection is explained under <a href="#c-perf">Application performance</a>'),
      (4, '<code>Microsoft.AspNetCore.App 10.0.16</code>', 'What the image actually has: patch 10.0.16. The program asked for 10.0.0 or later in the 10.0 line, so it runs on the newest patch installed. Patching the base image patches the framework without rebuilding the program'),
  ]))

# ---------------------------------------------------------------- libraries, package managers, lock files
A('''<h3 id="c-deps">Libraries, package managers and lock files</h3>
<p>Almost no program is written from nothing. A <dfn class="term">library</dfn> (also called a <dfn class="term">package</dfn> or, in .NET, a NuGet package) is code someone else wrote, published for others to use: a web framework, a date library, a database driver. A program's <dfn class="term">dependencies</dfn> are the libraries it uses. Those it names itself are <dfn class="term">direct dependencies</dfn>; the libraries they in turn need are <dfn class="term">transitive dependencies</dfn>, and they usually far outnumber the direct ones.</p>
<p>Each ecosystem has a <dfn class="term">package registry</dfn>, a public service that stores published libraries, and a <dfn class="term">package manager</dfn>, the tool that downloads a project's dependencies, works out their transitive dependencies and installs them. The project lists what it needs in a <dfn class="term">manifest</dfn>, usually with version <em>ranges</em> such as "Express 5.3.0 or any later 5.x". Ranges let fixes flow in, but they mean two builds a week apart can install different code. A <dfn class="term">lock file</dfn> records the exact version of every direct and transitive dependency that was installed, with a checksum of each, so that every later build installs exactly the same set. A <code>requirements.txt</code> with exact versions but no hashes, like the lab\'s, pins versions without checking the files. Version numbers mostly follow <dfn class="term">semantic versioning</dfn>: MAJOR.MINOR.PATCH, where a change to the first number may break programs that use the library, and the other two should not.</p>
''' + table(['Ecosystem', 'Registry', 'Package manager and build tool', 'Manifest', 'Lock file'], [
    ['Python', 'PyPI (pypi.org)', 'pip, Python\'s standard installer; uv as a faster alternative (P02-T04)', '<code>pyproject.toml</code>, or <code>requirements.in</code> for pip-tools', '<code>requirements.txt</code> from <code>pip-compile --generate-hashes</code> (pip-tools), <code>uv.lock</code>, or the standard <code>pylock.toml</code> (PEP 751; <code>pip lock</code>, experimental in pip 26)'],
    ['Java', 'Maven Central', 'Maven or Gradle (both download and build)', '<code>pom.xml</code> or <code>build.gradle</code>', 'None by default in Maven; Gradle has optional lock files. Pinning relies on exact versions in the manifest'],
    ['C#', 'NuGet (nuget.org)', '<code>dotnet</code> command (restore, build, publish)', '<code>.csproj</code> project file', '<code>packages.lock.json</code>, only if switched on'],
    ['TypeScript', 'npm registry (npmjs.com)', 'npm; pnpm and Yarn as alternatives', '<code>package.json</code>', '<code>package-lock.json</code>'],
]) + '''
<p>Each ecosystem has a command that prints the tree: <code>pipdeptree</code> (a small Python tool), Maven's <code>mvn dependency:tree</code>, <code>dotnet list package --include-transitive</code> and <code>npm ls --all</code>. The four trees below are for the same service. They are the most useful single view of an unfamiliar stack: what it is built on, how much code arrived without anyone choosing it, and what will need patching.</p>
''' + block('Python dependency tree · pipdeptree in python:3.15-slim · real capture, 15 Dec 2026', 'shell',
            cap('c05_py_tree.txt', marks={'fastapi==0.168.1': 1, 'pydantic_core [required: ==2.50.5': 2,
                                         '(*)': 3, 'uvicorn==0.57.0': 4})) +
  mtable([
      (1, '<code>fastapi==0.168.1</code>', 'One of the two direct dependencies: FastAPI, the web framework this phase uses in P02-T09'),
      (2, '<code>pydantic_core … ==2.50.5</code>', 'A transitive dependency pinned exactly by its parent. pydantic-core is compiled code (written in Rust), shipped as a ready-built <dfn class="term">wheel</dfn> per Python version and processor, so it is the kind of package that can block a Python upgrade if no wheel exists yet'),
      (3, '<code>(*)</code>', 'Already shown higher up the tree: <code>anyio</code> is needed by both FastAPI and Starlette but installed once'),
      (4, '<code>uvicorn==0.57.0</code>', 'The second direct dependency: Uvicorn, the web server that runs the FastAPI program. Two direct dependencies became 14 installed packages'),
  ]) +
  block('Java dependency tree · mvn dependency:tree in maven:3-eclipse-temurin-25 · real capture, 15 Dec 2026 (Maven\'s build lines before and after the tree omitted)', 'shell',
        cap('c07_mvn_tree.txt', marks={'spring-boot-starter-web:jar:4.2.0': 1, 'tomcat-embed-core': 2, 'snakeyaml': 3,
                                       'spring-core:jar:7.1.0': 4})) +
  mtable([
      (1, '<code>spring-boot-starter-web</code>', 'The only direct dependency: a <dfn class="term">starter</dfn>, an almost empty package whose job is to pull in a tested set of others. Spring Boot is the dominant Java framework for services'),
      (2, '<code>tomcat-embed-core</code>', 'Apache Tomcat, a web server, built into the program. The program carries its own web server rather than being deployed into one, which is how almost all modern Java services are packaged'),
      (3, '<code>snakeyaml</code>', 'A parser for YAML, a text format for configuration (P02-T05), present whether or not the program reads YAML. Transitive dependencies are code you did not choose but must still patch'),
      (4, '<code>spring-core:jar:7.1.0</code>', 'The Spring Framework itself. One direct dependency became 39 in the tree'),
  ]) +
  block('C# dependency list · dotnet list package in mcr.microsoft.com/dotnet/sdk:10.0 · real capture, 15 Dec 2026', 'shell',
        cap('c08_dotnet_tree.txt', marks={'No packages were found': 1})) +
  mtable([
      (1, '<code>No packages were found</code>', 'Zero NuGet packages. The web framework is part of the ASP.NET Core shared framework installed in the runtime image, so it is patched with the image rather than by the project'),
  ]) +
  block(f'Node.js dependency tree · npm ls in node:26-slim · real capture, 15 Dec 2026 (first 12 lines of the {NPM_TREE}-line tree, then the counts)', 'shell',
        from_text(NPM_SHOWN, marks={'`-- express@5.3.0': 1, 'deduped': 2, '--omit=dev --all --parseable': 3})) +
  mtable([
      (1, '<code>express@5.3.0</code>', 'The only runtime dependency: Express, the most used Node.js web framework'),
      (2, '<code>deduped</code>', 'Needed in several places, installed once in <code>node_modules</code>'),
      (3, '<code>--omit=dev</code> count', '66 lines, one of them the project itself: 65 packages ship to production. The 78 in the full count include the development-only <code>typescript</code> and the type definitions, which are needed to build but not to run'),
  ]) + '''
<p>One direct dependency each, and the totals were 14 Python packages, 39 Java libraries, 0 NuGet packages and 65 npm packages. None of these numbers is good or bad on its own. What matters is that someone owns keeping them current, which is where a <dfn class="term">software bill of materials (SBOM)</dfn>, a machine-readable list of every component in a build, comes in (P07-T06).</p>
''')

# ---------------------------------------------------------------- reading an unfamiliar project
A('''<h3 id="c-reading">Reading an unfamiliar project</h3>
<p>Architects are handed repositories they did not write: a supplier's integration service, an inherited portal, a proof of concept going to production. The first hour with one should answer four questions, and each ecosystem keeps the answers in predictable places.</p>
<ol>
<li><strong>What starts it?</strong> The <dfn class="term">entry point</dfn> is the code that runs first. In Java it is a class with a <code>public static void main</code> method; in C# a <code>Program.cs</code> file or a <code>Main</code> method; in Node.js the file named by <code>main</code> or the <code>start</code> script in <code>package.json</code>; in Python a module run with <code>python -m</code>, a file with an <code>if __name__ == "__main__":</code> block, or an object named on a server's command line, such as <code>uvicorn app:app</code>. A container image also has one: the <code>CMD</code> or <code>ENTRYPOINT</code> line of its <code>Dockerfile</code>, the text file of instructions from which the image is built (P01-T04).</li>
<li><strong>How is it built?</strong> The <dfn class="term">build file</dfn> tells the build tool what to compile and package: <code>pom.xml</code> or <code>build.gradle</code> in Java, the <code>.csproj</code> in .NET, the <code>scripts</code> in <code>package.json</code>, <code>pyproject.toml</code> in Python. A wrapper script such as <code>mvnw</code> or <code>gradlew</code> downloads the right version of the build tool itself.</li>
<li><strong>What does it depend on?</strong> The manifest and lock file from the previous section, and the runtime version, which the build file or Dockerfile states: <code>&lt;java.version&gt;</code>, <code>&lt;TargetFramework&gt;net10.0</code>, the <code>FROM</code> line, or <code>engines</code> in <code>package.json</code>.</li>
<li><strong>How is it configured?</strong> <dfn class="term">Configuration</dfn> is every setting that should change between environments without changing code: ports, connection strings, feature switches, log levels. Spring Boot reads <code>application.properties</code> or <code>application.yml</code>, with per-environment variants called <dfn class="term">profiles</dfn>; .NET reads <code>appsettings.json</code> and <code>appsettings.{Environment}.json</code>; Node.js and Python programs usually read environment variables directly. In every ecosystem an environment variable can override the file, which is how containers are configured, and secrets should never be in either file (P04-T11).</li>
</ol>
<p>The Java service from the lab shows why the first question can have two answers. A Spring Boot program is packaged as one <code>.jar</code> file, a zip archive of class files, with its 34 library jars inside it. The archive's <code>MANIFEST.MF</code> file names <code>Main-Class: org.springframework.boot.loader.launch.JarLauncher</code>, a small launcher that Spring Boot adds, and <code>Start-Class: example.rvw.HelloMeterApplication</code>, the program's own entry point. The JVM starts the first; the second is the one you read. The dependency tree listed 39 libraries and the archive holds 34 because the six empty starter packages are left out and one Spring Boot tool is added.</p>
''')

A('''<h4 id="c-read-langs">Reading Java, C# and TypeScript</h4>
<p>An architect is not expected to write these three languages fluently, but should be able to read them: to follow a supplier's code during a design review, check where configuration is read, or see what a function calls. The three versions of the lab service, read side by side, show that the languages share most of their shape. The C# copy uses ASP.NET Core's <em>minimal API</em> style, the shortest way to write a web API (an application programming interface, P01-T12) in .NET.</p>
''' + block('HelloMeterApplication.java · Spring Boot 4.2.0 on Java 25', 'java',
            src('java/src/main/java/example/rvw/HelloMeterApplication.java',
                marks={'@SpringBootApplication': 1, 'private static final Map<String, Long>': 2,
                       'public static void main': 3, '@GetMapping': 4})) +
  block('Program.cs · ASP.NET Core minimal API on .NET 10', 'csharp',
        src('dotnet/Program.cs', marks={'var latest': 5, 'WebApplication.CreateBuilder': 6, 'app.MapGet': 7, 'app.Run();': 8})) +
  block('src/server.ts · Express 5.3.0 on Node.js 26', 'typescript',
        src('node/src/server.ts', marks={'import type': 9, 'Record<string, number>': 10, '(req: Request, res: Response)': 11,
                                         'app.listen': 12})) +
  mtable([
      (1, '<code>@SpringBootApplication</code>', 'An <dfn class="term">annotation</dfn>: metadata starting with <code>@</code> that a framework reads at start-up. Spring scans for annotations to decide what to create; much of a Spring program\'s behaviour is declared this way rather than written as calls'),
      (2, '<code>private static final Map&lt;String, Long&gt;</code>', 'A Java declaration reads right to left: a map from text to whole numbers, belonging to the class (<code>static</code>), never reassigned (<code>final</code>), visible only inside it (<code>private</code>). The type is written before the name'),
      (3, '<code>public static void main</code>', 'The entry point, the method the JVM calls first'),
      (4, '<code>@GetMapping("/readings/latest")</code>', 'Routes HTTP GET requests for that path to the method below. Finding these annotations is how you list a Java service\'s endpoints'),
      (5, '<code>var latest</code>', 'C# with <code>var</code>: the compiler works out the type from the right-hand side. It is still statically typed'),
      (6, '<code>WebApplication.CreateBuilder(args)</code>', 'The start of an ASP.NET Core program. The builder reads configuration from <code>appsettings.json</code>, environment variables and the command line, in that order of increasing priority'),
      (7, '<code>app.MapGet</code>', 'The route, written as a call with a <dfn class="term">lambda</dfn>, a function without a name, introduced by <code>=&gt;</code>. Searching for <code>MapGet</code>, <code>MapPost</code> and similar lists a minimal API\'s endpoints'),
      (8, '<code>app.Run();</code>', 'Starts the web server and blocks until shutdown. The top of the file is the entry point; .NET generates the <code>Main</code> method around it'),
      (9, '<code>import type</code>', 'A TypeScript-only import of types, removed entirely from the JavaScript output. Section 06 shows what goes wrong without the word <code>type</code>'),
      (10, '<code>Record&lt;string, number&gt;</code>', 'TypeScript type annotations come after a colon, the reverse of Java and C#. They are checked by <code>tsc</code> and then erased: nothing checks them while the program runs'),
      (11, '<code>(req: Request, res: Response) =&gt;</code>', 'An arrow function, JavaScript\'s lambda, registered as the handler for the route'),
      (12, '<code>app.listen(8080, …)</code>', 'Opens the port and returns at once; the event loop keeps the process alive and calls the handler for each request'),
  ]) + '''
<p>Two habits make unfamiliar code readable quickly. First, find the declarations framework-style languages use to wire things up (annotations in Java, the builder in .NET, the <code>app.get</code> and <code>app.use</code> calls in Express), because they tell you what exists before you read how it works. Second, follow types: in Java and C# the type of every value is written or knowable, which is why these languages are easier to read in an unfamiliar codebase than plain JavaScript or untyped Python.</p>
''')

# ---------------------------------------------------------------- hosting implications
A('''<h3 id="c-hosting">What a stack implies for hosting</h3>
<p>Runtimes differ in three things that decide how a service is hosted and what it costs: how big the deployable image is, how long it takes to start, and how much memory it holds. The lab measured all three. Each start was timed from <code>docker run</code> to the first successful answer, five times per image, and the median is shown; the Node.js figure is therefore also an upper bound on Docker's own start overhead, about 0.3 s here. Memory is the container's use from <code>docker stats</code>, Docker's live view of each container's resources, idle and after 4,000 requests.</p>
''' + table(['Image', 'Download (compressed)', 'Disk usage', 'Start to first answer (median of 5)', 'First request', 'Warm request, median', 'Memory idle → after 4,000 requests'], [
    ['hello-python (CPython 3.15.3, FastAPI)', '64 MB', '259 MB', f'{r2(g("python","start_median"))} s', f'{sorted(g("python","first_ms"))[2]:.1f} ms', f'{g("python","warm_p50_ms"):.2f} ms', f'{g("python","mem_idle")} → {g("python","mem_loaded")}'],
    ['hello-java (Temurin 25 JRE, Spring Boot 4.2)', '136 MB', '514 MB', f'{r2(g("java","start_median"))} s', f'{sorted(g("java","first_ms"))[2]:.1f} ms', f'{g("java","warm_p50_ms"):.2f} ms', f'{g("java","mem_idle")} → {g("java","mem_loaded")}'],
    ['hello-dotnet (.NET 10.0.16, ASP.NET Core)', '98 MB', '342 MB', f'{r2(g("dotnet","start_median"))} s', f'{sorted(g("dotnet","first_ms"))[2]:.1f} ms', f'{g("dotnet","warm_p50_ms"):.2f} ms', f'{g("dotnet","mem_idle")} → {g("dotnet","mem_loaded")}'],
    ['hello-node (Node.js 26.15.0, Express 5.3)', '92 MB', '380 MB', f'{r2(g("node","start_median"))} s', f'{sorted(g("node","first_ms"))[2]:.1f} ms', f'{g("node","warm_p50_ms"):.2f} ms', f'{g("node","mem_idle")} → {g("node","mem_loaded")}'],
], cls='tw wide') + '''
<p class="lead-note">Measured 15 December 2026 on Docker Engine 29.10.1, one CPU and 512 MiB per container, on a two-core build host; the load came from a Python client on the same host, four connections. First request and warm figures are medians, the first-request median across the five starts. These are one small service's figures: they show the shape of each runtime, not the speed of a real application.</p>
<p>Read the table by column. <strong>Image size</strong> is almost all base image. Compressed, which is what a host downloads, the base images were 56 MB (Python), 122 MB (the Java runtime), 98 MB (.NET) and 92 MB (Node.js), and the programs with their libraries added at most 14 MB to them; the Java jar alone is a 20 MB layer before compression. Docker's <em>disk usage</em> figures are larger because its image store keeps both the downloaded layers and an unpacked copy. Larger images take longer to pull when a new host starts a copy, which matters most when a platform scales out under load. <strong>Start-up</strong> is where Java stands apart: 4.5 s against 0.3 to 0.6 s for the others, about 15 times Node.js. Most of that is the framework, not the JVM: Spring Boot reported 3.4 s for its own start, spent scanning annotations and wiring objects. <strong>The first request</strong> after start shows warm-up: 215 ms on the JVM and 100 ms on .NET, the cost of running code for the first time: classes loaded and initialised, and code interpreted before the JIT has compiled it, against 15 ms and 8 ms for Python and Node.js. <strong>Warm requests</strong> are all within a couple of milliseconds, so for a simple service the runtime hardly matters once it is running.</p>
''' + block('Spring Boot start time at one and two CPUs · docker run options shortened, the line taken from docker logs · real capture, 15 Dec 2026', 'shell',
            cap('c13_spring_start.txt', marks={'in 3.395 seconds': 1, 'in 1.768 seconds': 2})) +
  mtable([
      (1, '<code>Started … in 3.395 seconds (process running for 3.997)</code>', 'With one CPU: 0.6 s for the JVM to start, then 3.4 s for Spring to build the application'),
      (2, '<code>in 1.768 seconds</code>', 'With two CPUs, about half. JVM start-up is CPU-bound, so the small CPU allocations favoured by serverless platforms (those that start copies only when requests arrive and bill per second), such as a quarter or half a CPU, make a Java service start several times slower than on a developer\'s laptop'),
  ]) +
  block('Memory and threads of the four services after 2,000 requests each · real capture, 15 Dec 2026 (a separate run, so the figures differ from the table\'s)', 'shell',
        cap('c09_stats.txt', marks={'hello-python': 1, 'hello-java   ': 2, 'hello-node': 3})) +
  mtable([
      (1, '<code>hello-python … 2</code>', 'One Uvicorn process with almost no threads: requests are handled by an event loop, as in Node.js. To use more than one CPU, a Python service runs several processes'),
      (2, '<code>hello-java 134MiB … 29</code>', 'The JVM reserves memory for its heap, compiled code and metadata, and runs threads for the JIT compiler, the garbage collector and Tomcat\'s request pool'),
      (3, '<code>hello-node 33.57MiB … 7</code>', 'One JavaScript thread plus a few helper threads that V8 and Node.js use for compiling, garbage collection and file work'),
  ]) +
  block('The JVM sizes its heap from the container limit · real capture, 15 Dec 2026', 'shell',
        cap('c10_jvm_heap.txt', marks={'MaxHeapSize': 1, 'MaxRAMPercentage': 2})) +
  mtable([
      (1, '<code>MaxHeapSize = 134217728</code>', '128 MiB: the most memory the JVM will use for Java objects, chosen automatically (<code>ergonomic</code>) from the 512 MiB container limit'),
      (2, '<code>MaxRAMPercentage = 25.000000</code>', 'By default the heap is a quarter of the memory the container may use. In a container that runs one Java service this wastes most of the allocation; services usually set <code>-XX:MaxRAMPercentage=75</code>'),
  ]))

A('''<h4 id="c-perf">Application performance and runtimes</h4>
<p>P01-T15 left one question for this page: once the network is understood, what does the runtime add to a request's time? Four mechanisms account for most of it.</p>
<ul>
<li><strong>Warm-up.</strong> JIT-compiled runtimes run slowly for their first requests, as the table showed. A service that is restarted often, or scaled out just as load arrives, serves many of its requests cold. P01-T15's failure card on slow first users covers warming a new copy before it takes traffic; the runtimes add newer features that do some of the JIT's work in advance: Java's ahead-of-time cache, saved from a training run, and .NET's ReadyToRun, compiled at publish time. Both Java (GraalVM Native Image) and .NET (Native AOT) can also compile a whole program to machine code ahead of time, which starts in milliseconds at the price of a slower build and some framework features. None of these was measured here.</li>
<li><strong>Garbage collection.</strong> All four runtimes manage memory automatically: the program creates objects, and a <dfn class="term">garbage collector (GC)</dfn> finds the ones no longer used and frees their memory. Collection costs CPU and, in some designs, short pauses in which the program stops. Pauses show up as slow requests at the high percentiles (P01-T15), not in the average. The lab\'s JVM had a 41 ms 99th percentile against a 2 ms median, but that run began two seconds after start, so warm-up and pauses cannot be told apart without a GC log (<code>-Xlog:gc</code>); measure before blaming either.</li>
<li><strong>Concurrency model.</strong> The JVM and .NET run requests on many threads at once, so one process uses every CPU it is given. Node.js and the usual Python web servers run one event loop per process, so they use one CPU per process and scale by running more processes or more containers. A CPU-heavy step, such as a large calculation, blocks an event loop and every request waiting behind it.</li>
<li><strong>Memory per copy.</strong> A runtime's base memory is paid by every copy of a service. A JVM holding 130 MiB is unremarkable for one service and decisive for forty small ones, each run twice for resilience.</li>
</ul>
''')

# ---------------------------------------------------------------- recap blocks
A('''<h3 id="key-terms">Key terms</h3>
<dl class="defs">
<dt>Compiler</dt><dd>Translates source code into another form, such as bytecode or machine code, before it runs.</dd>
<dt>Interpreter</dt><dd>Carries out a program's instructions one at a time while it runs.</dd>
<dt>Bytecode</dt><dd>Compact instructions for a virtual machine rather than a real CPU; Java class files, .NET IL and Python's .pyc files.</dd>
<dt>Runtime</dt><dd>The program that runs your program: CPython, the JVM, the .NET runtime, Node.js.</dd>
<dt>JIT compiler</dt><dd>Part of a runtime that compiles frequently run bytecode to machine code during execution, causing warm-up.</dd>
<dt>LTS release</dt><dd>A runtime version maintained with fixes for several years; the default choice for production.</dd>
<dt>Transitive dependency</dt><dd>A library your program uses only because one of its own libraries needs it.</dd>
<dt>Lock file</dt><dd>The exact version and checksum of every installed dependency, so that builds repeat.</dd>
<dt>Entry point</dt><dd>The code that runs first when a program starts.</dd>
<dt>Garbage collector</dt><dd>The part of a runtime that frees memory the program no longer uses.</dd>
</dl>
<h3 id="build-up">From source to running service: the layers</h3>
<ol class="chain">
<li><span class="c-name">Source code and manifest</span><span class="c-desc">What the team writes, and the libraries it asks for in ranges.</span></li>
<li><span class="c-name">Dependency resolution</span><span class="c-desc">The package manager fixes exact versions, ideally recorded in a lock file.</span></li>
<li><span class="c-name">Build</span><span class="c-desc">The compiler turns source into an artefact: a jar, a dll, JavaScript, or nothing at all for Python.</span></li>
<li><span class="c-name">Image</span><span class="c-desc">The artefact, its libraries and a runtime base image, packaged for hosting.</span></li>
<li><span class="c-name">Runtime</span><span class="c-desc">Starts, warms up, collects garbage and handles concurrency, which sets start time, memory and tail latency.</span></li>
</ol>
<h3 id="compare">The four ecosystems compared</h3>
''' + table(['', 'Python', 'Java', 'C# / .NET', 'TypeScript / Node.js'], [
    ['Typing', 'Dynamic; optional hints checked by separate tools', 'Static, checked by the compiler', 'Static, checked by the compiler', 'Static in TypeScript, erased before running'],
    ['Build artefact', 'None: source shipped', '.jar of class files', '.dll of IL', 'JavaScript files'],
    ['Current production version (15 Dec 2026)', '3.15, supported to Oct 2031', 'Java 25 LTS', '.NET 10 LTS (to Nov 2028)', 'Node.js 26 LTS (to Apr 2029)'],
    ['Lab start to first answer', '0.58 s', '4.54 s', '0.42 s', '0.30 s'],
    ['Lab memory after load', '39 MiB', '128 MiB', '33 MiB', '39 MiB'],
    ['Concurrency', 'Event loop or processes; GIL', 'Many threads', 'Many threads', 'One event loop per process'],
    ['Typical strengths', 'Data, AI, automation, small APIs', 'Large back-office systems, supplier products', 'Microsoft estates, Windows, enterprise apps', 'Web front ends and back ends, one language for both'],
], cls='tw wide')
)
