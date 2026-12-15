from kit import *

S01 = []
A = S01.append

A('''<h3 id="c-lab">The lab used on this page</h3>
<p>Every capture comes from the official <code>python:3.15-slim</code> container image (Python 3.15.3 on Debian 13.8, with pip 26.3, Python's package installer, included), run as an ordinary user rather than root. Python 3.15 is the current release; P02-T01 explained how CPython compiles source to bytecode and runs it, so this page starts from writing the code. To follow along, start the same image with your working folder mounted:</p>
''' + block('Start the lab', 'shell', from_text('''$ docker run --rm -it --user "$(id -u):$(id -g)" -e HOME=/tmp/me \\
    -e PATH=/tmp/me/.local/bin:/usr/local/bin:/usr/bin:/bin \\
    -e UV_LINK_MODE=copy -v "$PWD:/work" -w /work python:3.15-slim bash''', all_out=False)) + '''
<p><code>--user</code> runs the container as you rather than as root, <code>HOME</code> gives it a writable home folder, <code>PATH</code> adds the folder where <code>pip install --user</code> puts commands (uv, a faster installer taught later on this page, is installed that way), <code>-v</code> mounts the current folder at <code>/work</code>, and <code>UV_LINK_MODE=copy</code> stops a uv warning that appears when its cache and the project sit on different file systems, as they do here. The captures were also run with <code>PIP_DISABLE_PIP_VERSION_CHECK=1</code>, so you may see a notice that a newer pip is available that the captures do not show. The example is the next piece of <code>rvw-tools</code>, the meter-reading tools for Ribble Vale Water (RVW, the fictional north-west water company this curriculum designs for): a small command, <code>rvw_tools.usage</code>, that takes two readings of one meter and reports the average daily use. It uses one outside library, so it also shows how dependencies are installed and pinned. The build machine reaches the internet through a proxy; that setting is a build-environment detail, not a learner step.</p>
''')

A('''<h3 id="c-types">Values and types</h3>
<p>Every value in Python has a <dfn class="term">type</dfn>, which decides what you can do with it. Python is <em>dynamically typed</em>: a variable is a name attached to a value, and the type belongs to the value, not the name. The capture runs a short script, <code>tour.py</code>, that evaluates expressions and prints each result with its type.</p>
''' + block('Built-in types · real capture, python:3.15-slim, 15 Dec 2026', 'shell',
            cap('c01_tour.txt', marks={'2 ** 100': 1, '0.1 + 0.2': 2, "len('m³'), len": 3, "b'RV2310'": 4, 'True + True': 5,
                                      "{'40012345'": 6, "(472345, '2026-12-01')": 7, "{'customer', 'smart', 'customer'}": 8})) + \
  mtable([
      (1, '<code>int</code>', 'Whole numbers of any size: no overflow, unlike many languages. Meter registers are held as integer litres'),
      (2, '<code>float</code>', 'A binary floating-point number. 0.1 + 0.2 is not exactly 0.3; the next section explains why'),
      (3, '<code>str</code> against <code>bytes</code>', 'A <code>str</code> is text, a sequence of characters: <code>m³</code> is 2. Encoded as UTF-8 it is 3 bytes, because ³ takes two (P01-T02)'),
      (4, '<code>bytes</code>', 'Raw bytes, written <code>b\'…\'</code>. Files and networks carry bytes; programs work in text. Convert at the edge with <code>.encode()</code> and <code>.decode()</code>, naming the encoding'),
      (5, '<code>bool</code>', '<code>True</code> and <code>False</code> are a kind of integer (1 and 0), so <code>True + True</code> is 2. <code>None</code> means "no value" and is tested with <code>is None</code>'),
      (6, '<code>list</code> and <code>dict</code>', 'A list is an ordered, changeable sequence. A dict maps keys to values and keeps the order items were added: here, account number to meter serial'),
      (7, '<code>tuple</code>', 'An ordered sequence that cannot be changed after it is made: a good fit for a fixed pair such as a reading and its date'),
      (8, '<code>set</code>', 'Unordered, with no duplicates: the repeated <code>customer</code> appears once. Used for membership tests and removing repeats'),
  ]) + '''
<p>Types split into <em>mutable</em> ones, which can be changed in place (list, dict, set), and <em>immutable</em> ones, which cannot (int, float, str, bytes, tuple). The difference matters when two names refer to the same value, and it causes one of the failures in <a href="#f-default">Section 06</a>.</p>
<p>A few operations cover most everyday code. Strings are built with <em>f-strings</em>, such as <code>f"line {line}: {problem}"</code>, which put values straight into text, and cleaned with methods such as <code>.strip()</code>, <code>.split(",")</code> and <code>.startswith("RV")</code>. Sequences are indexed from zero and <em>sliced</em> with <code>[start:end]</code>, so <code>serial[2:4]</code> is the year digits of <code>RV23104567</code>. <code>in</code> tests membership in any collection: <code>"smart" in sources</code>. A dict's <code>.get(key, default)</code> returns a default instead of failing when the key is missing. <code>len()</code>, <code>sorted()</code>, <code>sum()</code>, <code>min()</code> and <code>max()</code> work on any sequence. Comparisons use <code>==</code> for equal values and <code>is</code> only for identity, which in practice means only for <code>None</code>.</p>
''')

A('''<h3 id="c-decimal">Decimal for money and meter readings</h3>
<p>A <code>float</code> stores a number as a binary fraction: a whole number multiplied by a power of two. Many decimal fractions, including 0.1, have no exact binary form, just as 1/3 has no exact decimal form, so Python stores the nearest binary value it can, accurate to about 15 or 16 significant digits. The error is tiny, but it shows up when values are added, compared or printed, and in money it shows up as a penny that does not reconcile.</p>
''' + block('Float against Decimal · real capture, python:3.15-slim, 15 Dec 2026', 'shell',
            cap('c02_money.txt', marks={'float  3 * 1.10': 1, 'ten 0.1 added in a loop': 2, 'sum() of the same ten': 3, 'exact value of 0.1': 4, 'round(1.005, 2)': 5, 'Decimal 3 * 1.10': 6, 'Decimal 1.005, half up': 7, '0.125, default rounding': 8, 'Reading 472345 litres': 9, 'Charge, half up to 1p': 10})) + \
  mtable([
      (1, '<code>3 * 1.10</code> as float', 'Three items at £1.10 come to 3.3000000000000003: wrong in the 16th digit, and enough to fail an equality test'),
      (2, 'Added one at a time', 'A loop that adds 0.1 ten times, as most code adds things up, does not reach 1.0'),
      (3, '<code>sum()</code>', 'Since Python 3.12, <code>sum()</code> corrects float rounding as it goes, so it happens to get 1.0. Do not rely on either for money'),
      (4, 'The stored value of 0.1', 'What a float actually holds when you write 0.1'),
      (5, '<code>round(1.005, 2)</code>', 'Gives 1.0, not 1.01: the float nearest 1.005 is slightly below it, so a value meant to sit on a half-penny rounds the wrong way'),
      (6, '<code>Decimal</code>', 'The <code>decimal</code> module does arithmetic in base 10, so values such as 1.10 are held exactly and keep their decimal places: £3.30'),
      (7, 'The same half-penny', 'As a Decimal, 1.005 rounded half up to the penny is 1.01'),
      (8, 'The default rule', '<code>quantize</code> without <code>rounding=</code> uses banker\'s rounding (half to even): 0.125 becomes 0.12, where half up gives 0.13'),
      (9, 'Litres to m³', 'Readings are stored as whole litres, as RVW\'s data model requires, and converted to m³ only for display: 472.345'),
      (10, 'Rounding stated', '31.500 m³ at an illustrative £2.0417 per m³, rounded half up to the penny, the way the tariff says'),
  ]) + '''
<p>The practical rule: hold money and meter readings as integers in the smallest unit (pence, litres) or as <code>Decimal</code>, never as <code>float</code>. Create a Decimal from a string or an integer, <code>Decimal("1.10")</code>, not from a float, which would copy the float's error. Round once, at a stated point, with a stated rule, and always pass the rule: <code>quantize</code> without <code>rounding=</code> uses the decimal context's default, ROUND_HALF_EVEN ("banker's rounding", where a 5 goes to the even neighbour), while most tariffs say half up. Division can still need rounding even in Decimal, to 28 significant digits by default, which is another reason to name the rule. Floats remain right for measurements where tiny errors do not matter, such as a pump\'s flow rate in a model.</p>
<p>Dates and times need the same care. The <code>datetime</code> module has a <code>date</code> type for calendar days, as <code>usage.py</code> uses, and a <code>datetime</code> type for moments. A <code>datetime</code> can be <em>naive</em>, with no time zone, or <em>aware</em>, carrying one. RVW's data model stores every reading time in UTC (Coordinated Universal Time) and writes it with a <code>Z</code>, as in <code>2026-12-01T08:05:00Z</code>; <code>datetime.fromisoformat()</code> reads that into an aware value, and comparisons between aware values are then correct across the change to and from British Summer Time. Ordering or subtracting a naive and an aware value raises an error, a useful warning; testing them for equality does not, it is simply <code>False</code>, which can hide the same mistake.</p>
''')

A('''<h3 id="c-code">Control flow, functions and modules</h3>
<p>Python marks blocks of code by indentation, not braces: the lines indented under an <code>if</code>, <code>for</code> or <code>def</code> belong to it. <code>if</code>, <code>elif</code> and <code>else</code> choose between paths; <code>for</code> loops over any sequence; <code>while</code> loops until a condition fails. A <dfn class="term">function</dfn>, defined with <code>def</code>, takes arguments and returns a value; arguments can have defaults and can be passed by name. The whole of <code>usage.py</code> is below; the rest of this section explains its parts.</p>
''' + block('rvw-tools/rvw_tools/usage.py', 'python',
            src('rvw-tools/rvw_tools/usage.py', marks={'import argparse': 1, 'class ReadingError': 2, '@dataclass(frozen=True)': 3, '    @classmethod': 4,
                                                     'raise ReadingError(f"not DATE': 5, 'def average_daily_litres(earlier: Reading': 6,
                                                     'parser = argparse.ArgumentParser': 7, 'logging.basicConfig': 8, '    except ReadingError as exc:': 9,
                                                     'if __name__ == "__main__":': 10})) + \
  mtable([
      (1, 'Imports', 'Modules from Python\'s standard library (the modules that come with Python) first, then <code>tabulate</code>, the one outside library, which formats tables'),
      (2, 'A custom exception', 'A subclass of <code>ValueError</code> for "this reading cannot be used", so callers can catch exactly that'),
      (3, 'A dataclass', 'A class whose fields are listed with types; Python writes the constructor, comparison and printed form. <code>frozen=True</code> makes each reading unchangeable'),
      (4, 'A class method', 'An alternative constructor: <code>Reading.parse("2026-11-01:472345")</code> builds a Reading from text'),
      (5, '<code>raise … from</code>', 'Turns a low-level error (a bad date or number) into the program\'s own error, keeping the original as the cause'),
      (6, 'Type hints', 'Arguments and return value are annotated: two Readings in, a Decimal out. The result is rounded to a tenth of a litre, half up, with the rule named'),
      (7, '<code>argparse</code>', 'Declares the command\'s arguments; it writes the help text and rejects wrong usage'),
      (8, '<code>logging</code>', 'Messages go to the standard error stream with a level; <code>--verbose</code> lowers the threshold to show DEBUG messages'),
      (9, 'Errors to exit codes', 'A known error is logged and turned into exit code 1; anything unexpected still raises and shows a traceback, the list of calls that led to the error'),
      (10, 'The entry point', 'This block runs only when the file is run as a program, not when it is imported, and passes <code>main()</code>\'s return value to <code>sys.exit</code>'),
  ]) + '''
<p>A file of Python code is a <dfn class="term">module</dfn>; a folder of modules with an <code>__init__.py</code> file is a <dfn class="term">package</dfn>. <code>import</code> loads a module once and gives access to its names. Running <code>python -m rvw_tools.usage</code> runs a module inside a package by its import name, which is the reliable way to run code in a package. Inside the file, Python sets the special variable <code>__name__</code> to <code>"__main__"</code> when the file is the program being run and to the module\'s name when it is imported; that is why the last two lines run <code>main()</code> only in the first case. Keeping the work inside functions, with <code>main()</code> taking its arguments as a list, also lets P02-T07\'s tests call <code>main(["…", "…"])</code> directly.</p>
<p>Two loop forms are worth recognising because they appear everywhere. <code>for line, row in enumerate(reader, start=2):</code> gives each item with its position, which is how a validator reports line numbers. A <em>comprehension</em> builds a new collection from an old one in one line: <code>bad = [r for r in rows if r["source"] == "estimated"]</code> keeps the estimated readings, and <code>{r["meter_serial"]: r for r in rows}</code> builds a dict keyed by serial. They are clearer than the equivalent loop while they stay short; once a comprehension needs a comment to be understood, a plain loop is better. Functions should do one thing, take their inputs as arguments and return a result rather than changing global variables, which is what makes them possible to test and reuse.</p>
''')

A('''<h3 id="c-errors">Exceptions, files and context managers</h3>
<p>Errors in Python are <dfn class="term">exceptions</dfn>: objects raised with <code>raise</code> that travel up through the calling functions until a <code>try</code>/<code>except</code> block handles them, or the program stops with a <dfn class="term">traceback</dfn>, the list of calls that led to the error. Two habits matter. Catch only the exceptions you can do something useful with, by naming their class; a bare <code>except:</code> or <code>except Exception:</code> also catches programming mistakes and hides them. And define your own exception classes for your program\'s own failures, as <code>ReadingError</code> does, so that a caller can tell "this reading is wrong" from "the code is wrong".</p>
<p>A <code>try</code> statement has up to four parts: <code>try</code> holds the code that might fail; each <code>except SomeError</code> handles one kind of failure; <code>else</code> runs only if nothing failed; and <code>finally</code> runs in every case, which is where clean-up used to go before context managers. Exceptions form a family tree: <code>FileNotFoundError</code> and <code>PermissionError</code> are both kinds of <code>OSError</code>, and <code>ReadingError</code> is a kind of <code>ValueError</code>, so catching the parent catches all its children. Catch as low in the tree as you can and still handle every case you mean to.</p>
<p>Files, network connections and locks must be released when finished, even when an exception interrupts the work. A <dfn class="term">context manager</dfn>, used with <code>with</code>, does that: <code>with open("readings.csv", encoding="utf-8", newline="") as f:</code> closes the file when the block ends, however it ends. Always name the encoding when opening text files; without it, Python uses the operating system\'s default, which differs between Linux, macOS and Windows (P01-T02). <code>newline=""</code> is what the <code>csv</code> module expects, so it can handle line endings itself.</p>
''')

A('''<h3 id="c-classes">Classes, dataclasses and type hints</h3>
<p>A <dfn class="term">class</dfn> defines a new type: its data (attributes) and the functions that belong to it (methods). For an architect reading code, classes matter mostly as the shapes of the data: a <code>Reading</code>, an <code>Account</code>, a <code>Meter</code>. Most such classes are plain records, and a <dfn class="term">dataclass</dfn> writes them with no boilerplate: list the fields with their types, and Python provides the constructor, equality and a readable printed form, as the <code>--verbose</code> output in the next capture shows. Inheritance, where one class extends another, appears here only in <code>ReadingError(ValueError)</code>. <code>usage.py</code> works with calendar dates only, so its field is <code>read_on</code>; RVW's data model's <code>read_at</code> is a full UTC time, which the project in Section 10 uses.</p>
<p>When should code be a class at all? A good rule for scripts and small tools is to start with functions and plain data, and to introduce a class when several values always travel together (a record, so a dataclass) or when some data and the operations on it must stay consistent, such as a connection that must be opened before use and closed after. A class used only to hold a group of unrelated functions adds nothing that a module does not already provide. Reading a supplier's code, deep chains of classes inheriting from classes are a sign of design borrowed from larger systems, and worth asking about.</p>
<p><dfn class="term">Type hints</dfn> such as <code>register_litres: int</code> or <code>-&gt; Decimal</code> say what a value should be. Python does not check them when the program runs: <code>Reading(date.today(), "lots")</code> would be accepted. They are read by editors, which use them to warn and complete code, and by <em>type checkers</em> such as mypy, which read the whole program without running it and report mismatches. Validating data that comes from outside, such as a CSV (comma-separated values) file or a request to an API (P01-T12), is still the program\'s job (P02-T09 uses a library for it).</p>
''')

A('''<h3 id="c-style">Readable Python</h3>
<p>Python code is read far more often than it is written, and the community agrees on how it should look. PEP 8, one of the Python Enhancement Proposals (PEPs, the documents that record Python's design decisions and conventions), sets the style: four spaces per indent, <code>snake_case</code> for functions and variables, <code>CamelCase</code> for classes, <code>UPPER_CASE</code> for constants such as <code>UNUSUAL_LITRES_A_DAY</code>, and lines of a readable length. Nobody needs to enforce this by hand. A <em>formatter</em> rewrites code into one consistent layout automatically, and a <em>linter</em> reports likely mistakes, such as an unused import, a bare <code>except:</code> or a mutable default argument. Ruff, from Astral, the company that also makes uv (below), does both and is common in new projects; P02-T07 adds it to the checks a pull request must pass.</p>
<p>Beyond layout, readable Python has a recognisable shape: a docstring (the string at the top of a module, class or function) saying what it is for; names that say what a value is, such as <code>register_litres</code> rather than <code>r</code> or <code>x</code>; constants named instead of repeated as bare numbers; and small functions with one job each. An architect reviewing code can use these as quick signals. A file that follows them is usually easier to change safely; a file that ignores them usually has deeper problems as well.</p>
''')

A('''<h3 id="c-cli">Command-line programs: arguments, logging and exit codes</h3>
<p>Programs that run in pipelines and schedules are judged by three things: what arguments they accept, what they write to their output and error streams, and the exit code they return. P01-T03 explained exit codes: 0 means success and anything else failure, and a scheduler or pipeline acts on that number, not on the text. <code>argparse</code> handles the first and uses exit code 2 for wrong usage; <code>logging</code> handles the second, with levels (DEBUG, INFO, WARNING, ERROR) that can be raised or lowered without changing code; and <code>main()</code> returns the third.</p>
<p>The two output streams have different jobs. <em>Standard output</em> carries the program's result, the thing another program might read or a person might save; <em>standard error</em> carries messages about the run. <code>print</code> writes to standard output and <code>logging</code> writes to standard error by default, so <code>python -m rvw_tools.usage … &gt; result.txt</code> saves the table while warnings still appear on screen. Configure logging once, in <code>main()</code>, and give every module its own named logger, as <code>usage.py</code> does with <code>logging.getLogger("rvw_tools.usage")</code>; then one setting controls the whole program. P07-T09 later sends the same log records to a central service.</p>
''' + block('Exit codes and log levels · real capture, python:3.15-slim, 15 Dec 2026', 'shell',
            cap('c04_cli.txt', marks={'later reading is lower by 2345': 1, 'DEBUG rvw_tools.usage: parsed': 2, 'got 0 days': 3,
                                     '2921.8 litres a day is unusual': 4, 'the following arguments are required': 5, 'exit 2': 6})) + \
  mtable([
      (1, 'A lower reading', 'Rejected with exit code 1, the error at ERROR level. The data model rejects a reading lower than the meter\'s last'),
      (2, '<code>--verbose</code>', 'DEBUG messages appear, including the dataclass\'s printed form. Without the flag they are not shown'),
      (3, 'Same-day readings', 'Would divide by zero days; the function refuses them first. P02-T02\'s reviewer asked for exactly this case'),
      (4, 'Unusual use', 'Above 2,000 litres a day the data model says flag, not reject: a WARNING, and exit code 0'),
      (5, 'Wrong usage', '<code>argparse</code> prints the usage line and the problem'),
      (6, 'Exit code 2', 'The usual code for "called wrongly", distinct from 1, "called correctly, but the data is bad"'),
  ]))

A('''<h3 id="c-venv">Virtual environments, pip and pinned dependencies</h3>
<p>Outside libraries come from the <dfn class="term">Python Package Index</dfn> (PyPI), the public repository of Python packages, and are installed with <dfn class="term">pip</dfn>, the package installer that comes with Python. Installing everything into the one Python on a machine soon breaks: two projects need different versions of the same library, and system tools that depend on Python can be damaged. A <dfn class="term">virtual environment</dfn> (venv) is a folder with its own <code>python</code> and its own installed packages, linked to a base Python; each project gets one, usually called <code>.venv</code>, and it is never committed to Git.</p>
''' + block('A project, its venv and a pinned requirement · real capture, python:3.15-slim, 15 Dec 2026', 'shell',
            cap('c03_venv.txt', marks={"ModuleNotFoundError: No module named 'tabulate'": 1, '$ python3 -m venv .venv': 2, '/work/rvw-tools/.venv/bin/python': 3,
                                      'Successfully installed rvw-tools-0.1.0 tabulate-0.10.0': 4, 'tabulate==0.10.0': 5, 'exit 0': 6})) + \
  mtable([
      (1, 'Missing library', 'Run with the image\'s own Python, the import fails: <code>tabulate</code> is not installed there'),
      (2, '<code>python3 -m venv .venv</code>', 'Creates the environment: its own <code>bin/python</code>, <code>bin/pip</code> and an empty package folder'),
      (3, 'Activated', '<code>. .venv/bin/activate</code> puts the venv first on the path, so <code>python</code> and <code>pip</code> now mean the venv\'s'),
      (4, '<code>pip install -e .</code>', 'Installs this project in <em>editable</em> mode (code changes take effect without reinstalling) together with the dependencies its <code>pyproject.toml</code> declares. Run without <code>| tail</code>, it also prints a setuptools warning about editable installs; it is harmless here'),
      (5, 'Pinned', '<code>pip freeze</code> lists exactly what is installed, with versions. Saved as <code>requirements.txt</code>, it lets anyone rebuild the same environment'),
      (6, 'Works', 'Same command, now inside the venv'),
  ]) + '''
<p>The project describes itself in <code>pyproject.toml</code>, a file in TOML (a simple configuration format of sections and <code>key = value</code> lines) that every modern Python tool reads:</p>
''' + block('rvw-tools/pyproject.toml', 'toml',
            src('rvw-tools/pyproject.toml', marks={'name = "rvw-tools"': 1, 'requires-python': 2, 'dependencies = ': 3, 'build-backend': 4})) + \
  mtable([
      (1, 'Name and version', 'How the package is known to pip and to other projects'),
      (2, '<code>requires-python</code>', 'The Python versions the project supports; installers refuse others'),
      (3, '<code>dependencies</code>', 'What the project needs, as ranges: "tabulate 0.10 or later". A range says what will work; it does not fix what is installed'),
      (4, 'Build backend', 'The tool that turns the project into an installable package, here setuptools'),
  ]) + '''
<p>P02-T01 explained ranges and lock files across four ecosystems; in Python, that distinction is the core of dependency management. <code>pyproject.toml</code> states <em>compatible ranges</em>; a <dfn class="term">lock file</dfn> records the <em>exact versions</em>, ideally with a hash of each file (a fingerprint of its exact contents, P01-T13), that were tested together, so the same set is installed everywhere, every time. With pip, the pinned <code>requirements.txt</code> from <code>pip freeze</code> is the simple form: it fixes versions but, without hashes, does not check the files. The tool pip-tools produces a better one: <code>pip-compile</code> resolves a short list of top-level requirements into a full pinned file with hashes, and <code>pip install --require-hashes</code> then refuses any file whose contents differ. Python now also has a standard lock-file format, <code>pylock.toml</code> (PEP 751), which pip can write experimentally with <code>pip lock</code> (since pip 25.1 in 2025) and, since pip 26.1 in April 2026, install from (register).</p>
<figure class="diagram" id="dg-deps">
<svg viewBox="0 0 960 230" role="img" aria-labelledby="dgd-t dgd-d"><title id="dgd-t">From dependency ranges to identical environments</title><desc id="dgd-d">pyproject.toml states compatible ranges. A resolver turns them into a lock file of exact versions and hashes. Every environment, on a laptop, in a pipeline and in a container image, is built from the lock file, so all three hold the same packages.</desc>
<rect class="svg-box" x="20" y="70" width="220" height="90" rx="10"/><text class="svg-tb" x="36" y="100">pyproject.toml</text><text class="svg-tm" x="36" y="124">ranges: tabulate&gt;=0.10</text><text class="svg-tm" x="36" y="144">"what will work"</text>
<rect class="svg-acc" x="320" y="70" width="250" height="90" rx="10"/><text class="svg-tb" x="336" y="100">Lock file</text><text class="svg-tm" x="336" y="124">tabulate==0.10.0 + sha256</text><text class="svg-tm" x="336" y="144">"what was tested"</text>
<path class="svg-line" d="M240 115 H320" stroke-width="2"/><text class="svg-tm" x="248" y="106">resolve</text>
<rect class="svg-box" x="680" y="20" width="260" height="50" rx="10"/><text class="svg-t" x="696" y="50">.venv on a laptop</text>
<rect class="svg-box" x="680" y="90" width="260" height="50" rx="10"/><text class="svg-t" x="696" y="120">.venv in the pipeline</text>
<rect class="svg-box" x="680" y="160" width="260" height="50" rx="10"/><text class="svg-t" x="696" y="190">.venv in the container image</text>
<path class="svg-line" d="M570 115 C 620 115, 630 45, 680 45 M570 115 H680 M570 115 C 620 115, 630 185, 680 185" stroke-width="2"/><text class="svg-tm" x="588" y="106">install</text>
</svg>
<figcaption>Ranges are resolved once into exact versions; every environment is built from the lock file, never from the ranges.</figcaption>
</figure>
<p>A working pip-based routine, then, has three files and three commands. <code>pyproject.toml</code> holds the ranges. A short <code>requirements.in</code>, or the project file itself, is compiled by <code>pip-compile --generate-hashes</code> into <code>requirements.txt</code>, with every package, direct or indirect, pinned and hashed. Every environment, on a laptop, in a pipeline or in a container image, is built by <code>python -m venv .venv</code> and <code>.venv/bin/pip install --require-hashes -r requirements.txt</code>. Upgrading is a deliberate act: re-run <code>pip-compile --upgrade</code>, read what changed, run the tests and commit the new file in a pull request.</p>
''')

A('''<h3 id="c-uv">uv: the same job as one fast tool</h3>
<p><dfn class="term">uv</dfn>, from the company Astral, replaces pip, venv, pip-tools and Python installers with one program written in Rust, a compiled language. It manages a project from its <code>pyproject.toml</code>: <code>uv init</code> creates a project, <code>uv add</code> adds a dependency and installs it, <code>uv lock</code> writes <code>uv.lock</code>, <code>uv sync</code> makes <code>.venv</code> match the lock file exactly, and <code>uv run</code> runs a command inside that environment, syncing first. It can also download and manage Python versions itself. It is free and open source.</p>
''' + block('A uv project · real capture, python:3.15-slim, uv 0.13.15, 15 Dec 2026', 'shell',
            cap('c05_uv.txt', marks={'$ uv add tabulate': 1, '"tabulate>=0.10.0",': 2, 'hash = "sha256:e2cf': 3, '.python-version': 4,
                                    'error: The requested Python version `3.14` is incompatible': 5, 'Python 3.14.11': 6, 'Using CPython 3.14.11': 7})) + \
  mtable([
      (1, '<code>uv add</code>', 'Resolves, creates <code>.venv</code> if needed, installs and records the dependency, in one step'),
      (2, 'Written to <code>pyproject.toml</code>', 'The same standard file pip reads, so a uv project still installs with pip. <code>uv init</code> chose <code>uv_build</code>, uv\'s own build backend'),
      (3, '<code>uv.lock</code>', 'Every package with its exact version, source and the SHA-256 hash of each file, both the source archive (sdist) and the built wheel. Commit it'),
      (4, '<code>.python-version</code>', 'The Python version the project uses, written by <code>uv init</code> (here 3.15, the interpreter it found); <code>uv python pin</code> changes it'),
      (5, 'Pin refused', 'uv downloaded Python 3.14 but would not pin it: this project\'s <code>requires-python</code> says 3.15 or later'),
      (6, 'Managed Python', '<code>uv python list --only-installed</code> shows the versions uv has; <code>--no-project</code> runs outside any project, here with 3.14.11, without changing the system\'s Python'),
      (7, 'Its own choice', 'For <code>rvw-tools</code>, which allows 3.14 and later, uv preferred the Python it manages over the system\'s 3.15. Pin the version to make the choice explicit'),
  ]) + '''
<p>uv\'s main practical advantage is speed. The capture installs the same ten top-level requirements, 28 packages once resolved, three ways:</p>
''' + block('Install time, pip against uv · real capture, python:3.15-slim, 15 Dec 2026 (one run each)', 'shell',
            cap('c06_speed.txt', marks={'real 14.46s': 1, 'real 2.02s': 2, 'real 0.20s': 3})) + \
  mtable([
      (1, 'pip, no cache', '14.5 seconds to download and install 28 packages; <code>time</code> reports how long the command took'),
      (2, 'uv, empty cache', 'About 2 seconds for the same set, into a venv made by <code>uv venv</code> after <code>uv cache clean</code> emptied the cache: parallel downloads and a faster installer'),
      (3, 'uv, warm cache', 'Under a quarter of a second: the packages were already downloaded and unpacked in uv\'s cache, so uv only had to place them in <code>.venv</code>. It normally clones or hard-links them; here it copied them (<code>UV_LINK_MODE=copy</code>) and was still this fast'),
  ]) + '''
<p>These are single runs on one machine, so treat them as an order of magnitude, not a benchmark. For one small dependency the difference is negligible; it grows with the number of packages and the number of times an environment is built, which is why it matters most in automated pipelines that rebuild environments on every run (continuous integration, CI, P07).</p>
<p>In a pipeline, uv is used in a fixed form: <code>uv sync --locked</code> installs exactly what <code>uv.lock</code> records and fails if the lock file no longer matches <code>pyproject.toml</code>, so nobody can change dependencies without updating the lock file in the same pull request. <code>uv run</code> then runs the tests or the program. uv also offers a pip-compatible interface, <code>uv pip install</code> and <code>uv pip compile</code>, which is what the speed capture used, and <code>uv export</code> writes a pinned <code>requirements.txt</code> from <code>uv.lock</code> for platforms that only accept requirements files. Because both tools read the same <code>pyproject.toml</code>, a team can move from one to the other without rewriting its project, only its install commands.</p>
''')

A('''<h3 id="key-terms">Key terms</h3>
<dl class="defs">
<dt>Module and package</dt><dd>A file of Python code; a folder of modules with an <code>__init__.py</code>.</dd>
<dt>Exception</dt><dd>An error object raised and passed up the calls until handled; unhandled, it ends the program with a traceback.</dd>
<dt>Context manager</dt><dd>Used with <code>with</code>; releases a resource, such as a file, however the block ends.</dd>
<dt>Dataclass</dt><dd>A class for records: fields with types, and generated constructor, equality and printing.</dd>
<dt>Type hint</dt><dd>An annotation of what a value should be, checked by tools, not at run time.</dd>
<dt>Decimal</dt><dd>Exact base-10 arithmetic, for money and meter readings.</dd>
<dt>Virtual environment</dt><dd>A folder with its own Python and packages, one per project.</dd>
<dt>Lock file</dt><dd>The exact versions and file hashes of every package, tested together.</dd>
<dt>Exit code</dt><dd>The number a program returns: 0 for success, others for kinds of failure.</dd>
</dl>
<h3 id="build-up">From source file to a running, reproducible program: the layers</h3>
<ol class="chain">
<li><span class="c-name">Module</span><span class="c-desc">Code in a <code>.py</code> file: types, functions, classes, exceptions.</span></li>
<li><span class="c-name">Package</span><span class="c-desc">Modules in a folder, run with <code>python -m</code> and an entry point.</span></li>
<li><span class="c-name">Project</span><span class="c-desc"><code>pyproject.toml</code>: name, Python versions, dependency ranges, build backend.</span></li>
<li><span class="c-name">Lock</span><span class="c-desc">Exact versions and hashes: <code>requirements.txt</code> from pip, or <code>uv.lock</code>.</span></li>
<li><span class="c-name">Environment</span><span class="c-desc">A venv built from the lock, the same on a laptop, a pipeline and a server.</span></li>
</ol>
<h3 id="compare">pip with venv, and uv, compared</h3>
''' + table(['', 'venv + pip (with pip-tools)', 'uv'], [
    ['What it is', 'Tools included with Python, plus pip-tools from PyPI', 'One separate program from Astral'],
    ['Speed (capture above)', '14.5 s for 28 packages', 'About 2 s uncached; 0.2 s cached'],
    ['Lock file', '<code>requirements.txt</code> from <code>pip freeze</code>, or from <code>pip-compile</code> with hashes', '<code>uv.lock</code>, with hashes, for every platform at once'],
    ['Python versions', 'Installed separately (operating system, installer or image)', '<code>uv python install</code> and <code>uv python pin</code>'],
    ['What a pipeline needs', 'Python, then <code>pip install --require-hashes -r requirements.txt</code> in a venv', 'uv installed, then <code>uv sync --locked</code>'],
    ['Choose it when', 'Nothing extra may be installed; a supplier or platform expects requirements files; teaching the basics', 'Teams want speed and one tool; many environments are built; the organisation allows it'],
], cls='tw wide'))
