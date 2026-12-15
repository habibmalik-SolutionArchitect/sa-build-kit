from kit import *

S02 = '''<p>Python is the language of most integration scripts, data pipelines, automation and AI work that an architect will meet, and the one this curriculum uses to build prototypes. An architect does not need to write production Python, but needs to read it well enough to review a supplier's script, judge whether a prototype could become a service, and write small tools and proofs of concept. The judgements that matter are rarely about syntax. They are whether money is calculated exactly, whether a failure is reported to the scheduler or silently ignored, whether the same code will install the same way next month, and whether the Python version it runs on will still receive security fixes.</p>
<p>Those questions decide real outcomes: a reconciliation that is off by pennies every month, an overnight job that has been failing quietly for weeks, a build that breaks because a library released a new version, an audit finding for unsupported software. Each has a cheap answer when the code is written and an expensive one later. AI roles in particular expect a working prototype from a candidate (P02-T11 adds a feature to rvw-tools with an AI assistant), and a prototype that cannot be reinstalled on another machine is not one.</p>
'''

S03 = '''<ol>
<li><strong>Which Python version does it run on, and until when is that supported?</strong> P02-T01 showed why a runtime version is a dependency with an end date; for Python, the answer is in <code>requires-python</code> and the image.</li>
<li><strong>Can I rebuild exactly this environment on a clean machine?</strong> Look for a lock file or pinned requirements, not just names.</li>
<li><strong>What happens when it fails?</strong> An exit code the scheduler can act on, and a log line a person can read.</li>
<li><strong>How are money and quantities represented?</strong> Integers in the smallest unit or Decimal; a float in a financial calculation is a finding.</li>
<li><strong>Where do its inputs come from, and who checks them?</strong> Type hints do not; validation at the edge does.</li>
</ol>
<p>The beginner's mistake is to judge a script by whether it worked once on the author's laptop. Experienced architects judge it by whether it fails loudly, installs reproducibly and can be read by the next person.</p>
<div class="callout frame" id="expert-frame"><div class="clabel">Expert frame</div>
<p>A Python project is a recipe card plus a shopping list. The code is the recipe. <code>pyproject.toml</code> is the shopping list written as "flour, about 500 g, any brand"; the lock file is the receipt from the shop, naming the exact brand and batch that were bought and worked. The virtual environment is the kitchen counter where only this recipe's ingredients are laid out.</p>
<p class="limit"><b>Where the analogy breaks:</b> a receipt does not check what is in the bag; a lock file with hashes does. If anyone swaps a package for a different file with the same name and version, the hash will not match and the install will stop.</p>
</div>
'''

S04 = '''<h3 id="ex-bill">Calculating a charge exactly</h3>
<p>A customer's readings are 472,345 litres on 1 November and 481,345 litres on 1 December. Take an illustrative tariff of £2.0417 per m³ used plus a standing charge of £0.3123 a day. The tariff says the bill total is rounded to the nearest penny, half up.</p>
''' + table(['Step', 'Calculation (Decimal)', 'Result'], [
    ['Use', '(481,345 − 472,345) litres ÷ 1,000', '9.000 m³'],
    ['Volume charge', '9.000 × £2.0417', '£18.3753'],
    ['Standing charge', '30 days × £0.3123', '£9.3690'],
    ['Total, rounded once', '£18.3753 + £9.3690 = £27.7443, rounded', '<strong>£27.74</strong>'],
    ['Total if each line is rounded first', '£18.38 + £9.37', '£27.75'],
]) + '''
<p>The two methods differ by a penny. Neither is wrong as arithmetic; only one matches the tariff, and over 1.9 million customers a penny a bill is £19,000. The code must round exactly where the rule says, once, with the rule named: <code>total.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)</code>. With floats this sum happens to print as 27.7443, but adding the 30 daily standing charges one at a time first gives 27.74430000000001, and a value meant to sit exactly on a half-penny can land on the wrong side of it: <code>round(1.005, 2)</code> gives 1.0 (Section 01). That is why the rule is Decimal throughout, not "float and round at the end", and why the rounding rule is passed to <code>quantize</code> every time.</p>

<h3 id="ex-review">Reading a supplier's script</h3>
<p>A supplier hands over a script that sends a monthly usage summary to RVW's billing partner. The architect is asked whether it can go into the overnight schedule. Read as a reviewer, it has six findings, in order of importance.</p>
''' + block('summary.py from the supplier · worked example', 'python', from_text('''import csv, requests

API_KEY = "rvwk_live_example_do_not_use"

def total(rows):
    t = 0.0
    for r in rows:
        t = t + float(r["charge"])
    return round(t, 2)

def main():
    try:
        rows = list(csv.DictReader(open("readings.csv")))
        requests.post("https://billing.example/api", json={"total": total(rows)},
                      headers={"X-Key": API_KEY})
    except:
        print("something went wrong")

main()''', marks={'API_KEY = ': 1, 't = 0.0': 2, 'open("readings.csv")': 3, 'requests.post(': 4, 'except:': 5, 'main()': 6}, all_out=True)) + \
    mtable([
        (1, 'A key in the code', 'Blocking: a credential committed to source (P02-T02). Read it from the environment or a secret store (P04-T11), and revoke this one'),
        (2, 'Money as float', 'Blocking: sum the charges as <code>Decimal</code> and round once with a stated rule. <code>round()</code> on a float rounds half to even, which may not be the tariff\'s rule'),
        (3, 'File opened without <code>with</code> or an encoding', 'The file may not be closed, and its encoding depends on the machine it runs on'),
        (4, 'No timeout, no status check', 'A slow or failing billing service hangs the job or is ignored (P02-T06)'),
        (5, 'Bare <code>except:</code>', 'Blocking: every failure, including bugs, prints one line and the script ends with exit code 0, so the scheduler records success'),
        (6, 'No entry point, no requirements', 'Runs on import; <code>requests</code> is not declared or pinned anywhere, so nobody can rebuild its environment'),
    ]) + '''
<p>The answer to "can it go into the schedule?" is "not yet": three findings are blocking, and none is about style. Each fix is a few lines, and <code>usage.py</code> in <a href="#c-code">Section 01</a> shows the pattern for most of them.</p>

<h3 id="ex-handover">Making a script reproducible for handover</h3>
<p>An RVW analyst has a working script, run by hand each month, that the team now wants to keep. Making it something another person can install and run takes about an hour:</p>
<ol>
<li><strong>Give it a project file.</strong> A <code>pyproject.toml</code> with a name, <code>requires-python = "&gt;=3.15"</code>, and the libraries it imports as dependencies.</li>
<li><strong>Lock the dependencies.</strong> In a fresh venv, install and run it, then <code>pip freeze &gt; requirements.txt</code>; or <code>uv lock</code> for a uv project. Commit the lock file, not the venv.</li>
<li><strong>Give it an entry point.</strong> Move the work into <code>main()</code> and end with the <code>if __name__ == "__main__"</code> block, so it can be run with <code>python -m</code> and tested.</li>
<li><strong>Make failure visible.</strong> Replace <code>print</code> for problems with <code>logging</code>, and return a non-zero exit code on any failure.</li>
<li><strong>Prove it.</strong> On a clean machine or container, follow only the README: create the venv, install from the lock file, run it. If any step needs the author, the handover is not finished.</li>
</ol>
'''

S05 = '''<ol>
<li><strong>Choose the Python version first.</strong> Pick the newest release your libraries and platform support, and note its end-of-support date: each version receives fixes for five years (register).</li>
<li><strong>Use a virtual environment for every project,</strong> never the system Python. On Debian and Ubuntu, pip refuses to install into the system Python for this reason.</li>
<li><strong>Declare ranges, lock exact versions.</strong> Ranges in <code>pyproject.toml</code>; exact versions with hashes in a lock file that is committed and used by every install.</li>
<li><strong>Pick one tool per repository</strong> and write its commands in the README: venv and pip (with pip-tools for hashes), or uv. Mixing them in one project produces two sources of truth.</li>
<li><strong>Prefer uv where environments are built often</strong> (pipelines, many developers, containers) and the organisation allows the tool; prefer pip where nothing extra may be installed or a platform expects requirements files.</li>
<li><strong>Update deliberately.</strong> Re-lock on a schedule, review what changed, and let the tests decide (P02-T07).</li>
</ol>
<p><em>Worked:</em> RVW's pipelines rebuild Python environments about 120 times a working day across its teams. With a dependency set like the capture's, pip took 14.5 seconds and uv about 2 seconds without a cache: about 12.5 seconds saved per build, 25 minutes of pipeline time a day, and about 104 hours over 250 working days. That is a real saving in waiting time and runner cost, not a reason on its own to change a tool that works. For the Python version, 3.15 is supported until October 2031 and 3.14 until October 2030; a new service should start on 3.15 so that its first forced upgrade is five years away, not four.</p>
'''

S06 = fcard('f-float', 'Totals are a penny out, now and then', 'Silent',
            '<p>A monthly reconciliation between the billing system and a Python report differs by a penny or two on a few accounts, never the same ones.</p>',
            '<p>The report sums charges as floats and rounds at the end. Most decimal fractions are stored inexactly, and values that should land exactly on a half-penny land just above or below it, so they round differently from the billing system, which uses exact decimal arithmetic.</p>',
            '<p>Search the code for <code>float(</code>, <code>round(</code> and arithmetic on money columns. Recalculate one disputed account with <code>Decimal</code> and the tariff\'s rounding rule and compare.</p>',
            '<p>Parse amounts with <code>Decimal(text)</code>, keep them as Decimal throughout, and round once with <code>quantize</code> and the stated rule.</p>',
            '<p>Make "no float for money or readings" a review rule, and add a test with a value that falls exactly on a half-penny.</p>') + \
    fcard('f-venv', 'Works when you run it, fails when the scheduler does', 'Loud',
          '<p>The script runs perfectly from a terminal. Run by the scheduler at 02:00, it fails at once with <code>ModuleNotFoundError: No module named \'tabulate\'</code>, or with a syntax error on code that is plainly valid.</p>',
          '<p>The terminal had the virtual environment activated, so <code>python</code> meant <code>.venv/bin/python</code>. The scheduler starts a fresh shell with no activation, so <code>python3</code> means the system\'s interpreter: a different version, without the project\'s libraries.</p>',
          '<p>In the job, log <code>sys.executable</code> and <code>sys.version</code>, or run <code>which python3</code> in the scheduler\'s environment. It names the system path, not the venv.</p>',
          '<p>Call the venv\'s interpreter by its full path in the job, such as <code>/srv/rvw-tools/.venv/bin/python -m rvw_tools.usage</code>, or use <code>uv run</code> with the project folder set.</p>',
          '<p>Never rely on activation outside an interactive shell. In containers, put the venv\'s <code>bin</code> first on <code>PATH</code> in the image itself.</p>') + \
    fcard('f-naive', 'Readings are an hour out, twice a year', 'Gradual',
          '<p>Around the end of March and the end of October, some readings appear out of order or an hour off, and a few are rejected as lower than the previous one.</p>',
          '<p>The code parses times without a time zone (<em>naive</em> datetimes) and treats them as local UK time. When the clocks change, one hour in spring does not exist and one hour in autumn happens twice, so local times stop sorting in the order the readings were taken.</p>',
          '<p>Find where times are parsed: <code>datetime.strptime</code> or <code>fromisoformat</code> on text without an offset, or <code>datetime.now()</code> with no zone. Replay the readings from the last Sunday in October in UTC and compare.</p>',
          '<p>Parse and store every time as an aware UTC <code>datetime</code>, as RVW\'s data model requires, and convert to UK time only for display.</p>',
          '<p>Reject times without an offset at the edge, as the project\'s <code>Z</code> rule does, and add a test with readings either side of a clock change.</p>') + \
    fcard('f-default', 'A list fills up with readings from earlier calls', 'Silent',
          '<p>A function that collects warnings returns warnings from previous calls as well as its own, and the list grows for as long as the program runs.</p>',
          '<p>The function was written <code>def check(row, warnings=[]):</code>. A default value is created once, when the function is defined, so every call that omits the argument shares the same list and appends to it.</p>',
          '<p>Call the function twice without the argument and print the result: the second call shows the first call\'s items.</p>',
          '<p>Default to <code>None</code> and create a new list inside: <code>if warnings is None: warnings = []</code>.</p>',
          '<p>Never use a mutable value (list, dict, set) as a default argument. Linters flag it automatically.</p>')

S07 = ap('Shared interpreter', 'Installing into the system Python',
         'one Python for everything is simpler: install packages once with <code>sudo pip</code> and every script can use them.',
         'projects fight over versions; an upgrade for one breaks another; operating-system tools that use Python can be damaged. Debian and Ubuntu now refuse such installs outright, so teams add <code>--break-system-packages</code> and the damage follows.',
         'one virtual environment per project, built from its lock file; in containers, a venv or a dedicated image per service.') + \
    ap('Script as system', 'One long script that grew into a service',
       'it works, so adding the next feature to the same file is the fastest way forward.',
       'a 2,000-line file with no functions, global variables and hard-coded paths cannot be tested, reviewed or safely changed, and only its author can run it. Every change risks every feature.',
       'split it into a package of modules with functions that take inputs and return results, a <code>main()</code> entry point, a project file and a lock file, one piece at a time.') + \
    ap('Hints as checks', 'Treating type hints as validation',
       'the function is annotated <code>register_litres: int</code>, so bad data cannot reach it.',
       'Python does not check hints at run time. A CSV value of "72000.5" or "" flows through until it fails somewhere far from its source, or is silently accepted.',
       'validate every input at the edge (file, API, queue) and turn bad input into a clear error; use type checkers for the code, and validation for the data.')

S08 = '''<p>Asked to review a Python repository, or to judge whether a prototype can become a service, an architect can work through these steps without running the code first.</p>
<ol class="diag">
<li><p class="dq">Which Python, and until when?</p><code>requires-python</code> in <code>pyproject.toml</code>, <code>.python-version</code>, the Dockerfile\'s base image<p class="dread"><b>Judge:</b> a supported version with at least a year of fixes left, stated in one place. No version stated is a finding.</p></li>
<li><p class="dq">Can the environment be rebuilt exactly?</p><code>uv.lock</code>, or a <code>requirements.txt</code> with <code>==</code> pins and ideally hashes; the README\'s install steps<p class="dread"><b>Judge:</b> a committed lock file used by the pipeline. Names without versions, or no file at all, mean the next install may differ.</p></li>
<li><p class="dq">How does it start?</p>The entry point: <code>[project.scripts]</code>, a <code>__main__</code> block, or the command in the Dockerfile or scheduler<p class="dread"><b>Judge:</b> one documented way to run it. Code that runs on import cannot be tested.</p></li>
<li><p class="dq">What happens on failure?</p>Search for <code>except</code>, <code>sys.exit</code>, <code>print(</code> and <code>logging</code><p class="dread"><b>Judge:</b> named exceptions, logging with levels, non-zero exit codes. Bare <code>except:</code> and print-only error handling are findings.</p></li>
<li><p class="dq">Are money and quantities exact?</p>Search for <code>float(</code> and arithmetic on amounts<p class="dread"><b>Judge:</b> Decimal or integer units throughout, one rounding point with a named rule.</p></li>
<li><p class="dq">What does it trust?</p>Where input is read (files, APIs, environment) and where it is checked; any secrets in the code<p class="dread"><b>Judge:</b> input validated at the edge; configuration and secrets from the environment, never in the repository.</p></li>
</ol>
'''

S09 = '''<p><strong>Security.</strong> Every dependency is code that runs with your program\'s permissions, and PyPI is open to anyone. Attackers publish packages with names one typo away from popular ones (<em>typosquatting</em>), or take over a real package\'s account. Defences, in order: depend on few, well-maintained packages; review each new dependency before adding it; install only from a lock file with hashes, so a changed file is refused; and where policy requires, install from an internal mirror of approved packages. PyPI shows, for packages built in public pipelines, a signed record of where each file was built (an <em>attestation</em>); pip 26.3 is one. Run programs as an ordinary user, never root, as the captures do. P07-T06 covers the software supply chain in full.</p>
<p><strong>Cost.</strong> Python, pip, pip-tools and uv are free and open source; the costs are people\'s time and pipeline time. From <a href="#decision">Section 05</a>, uv\'s faster installs saved about 104 hours of pipeline time a year at RVW\'s build volume, which is worth having but small beside the cost of one failed overnight job or one unreproducible handover. The larger costs are upgrades: each Python version is supported for five years, so every service needs a planned upgrade at least that often, and a stack of pinned libraries needs regular, tested updates.</p>
<p><strong>Compliance.</strong> Cyber Essentials, the UK government-backed baseline security scheme, requires software, including interpreters such as Python and the libraries a service uses, to be supported and updated; a service on a Python version past its end of support fails that requirement (register). Licences matter too: most Python libraries use permissive licences, but some impose conditions on redistribution, and P07 adds a licence check to the pipeline. Financial calculations that feed bills are subject to regulatory scrutiny in a regulated utility, which is a further reason for exact arithmetic and a stated rounding rule.</p>
'''

S10 = '''<div class="project"><span class="tag">Project · 75 minutes · £0</span>
<h3 id="proj">rvw-tools v0: check a readings file</h3>
<p class="pmeta">Needs: Docker and the lab image from <a href="#c-lab">Section 01</a>, or Python 3.15 on your machine. Work in your <code>rvw-tools</code> repository from P02-T02, on a branch.</p>
<ol class="psteps">
<li>Create the project: a <code>pyproject.toml</code> like the one in <a href="#c-venv">Section 01</a> (no dependencies are needed this time), a package folder <code>rvw_tools/</code> with <code>__init__.py</code>, and a virtual environment: <code>python3 -m venv .venv</code>, <code>. .venv/bin/activate</code>, <code>pip install -e .</code>. Add <code>.venv/</code> to <code>.gitignore</code>. (With uv instead: <code>uv sync</code> creates the venv and installs the project, and <code>uv run python -m rvw_tools.check readings_sample.csv</code> runs it without activation.)</li>
<li>Save the sample file below as <code>readings_sample.csv</code>. Write <code>rvw_tools/check.py</code> with a <code>main(argv)</code> that takes the file name with <code>argparse</code> and opens the file with <code>with open(…, encoding="utf-8", newline="")</code> and <code>csv.DictReader</code>.
''' + block('readings_sample.csv', 'csv', src('readings_sample.csv')) + '''</li>
<li>Check each row against the data model\'s rules: <code>account_number</code> is 8 digits starting with 4; <code>meter_serial</code> is <code>RV</code> and 8 digits; <code>register_litres</code> is a whole number from 0 to 99,999,999; <code>read_at</code> is an ISO 8601 time (the international date-and-time format) in UTC ending in <code>Z</code>, and not in the future; and a reading is not lower than the previous valid reading for the same meter. A replaced meter has a new serial and starts again near 0, so compare each reading only with earlier readings of the same <code>meter_serial</code>, never of the same account: the last row of the sample is such a replacement. (Ignore register wrap-around for v0.) The sample is a small file of its own, not the generated 50,000-account data set, so its dates do not follow that set.</li>
<li>Print one line per problem with its line number in the file, then a summary. Exit with 1 if any row is invalid, 0 if all are valid, and 2 if the file cannot be read or its header is wrong. Use <code>logging</code> for the last case and <code>print</code> for the report.</li>
<li>Hold the register as an <code>int</code>; if you show m³, use <code>Decimal</code>. Use one function per rule or a function that returns a list of problems for a row, so that P02-T07 can test them.</li>
<li>Run it on the sample, on a file with only the first three data rows, and on a file name that does not exist, and check <code>echo $?</code> each time. A correct solution produces the result below (the wording of your messages may differ; the line numbers, the count and the exit codes should not):
''' + block('Expected results · real capture of the reference solution, python:3.15-slim, 15 Dec 2026', 'shell',
            cap('c07_project_key.txt', marks={'line 5:': 1, 'line 9:': 2, '6 of 11 rows invalid': 3, 'all 3 rows valid': 4, 'exit 2': 5})) + \
    mtable([
        (1, 'Line numbers', 'Line 1 is the header, so the first data row is line 2'),
        (2, 'Lower reading', 'Meter RV22000001 read 118,200 on 1 November and 117,900 on 1 December: rejected'),
        (3, 'Summary and exit 1', 'Six of the eleven data rows break a rule. Line 12, account 40012346\'s new meter RV26000009 at 350 litres, is valid: a solution that compared it with the old meter\'s 118,200 would wrongly report it'),
        (4, 'Clean file', 'Exit code 0'),
        (5, 'Unreadable file', 'Logged at ERROR; exit code 2, not 1, because the problem is the call, not the data'),
    ]) + '''</li>
<li>Commit on a branch, push and open a pull request. The description says which rules are checked and which are not yet (wrap-around, duplicates).</li>
</ol>
<div class="deliv"><b>Deliverable:</b> a pull request in <code>rvw-tools</code> containing <code>pyproject.toml</code>, <code>rvw_tools/check.py</code> and the sample file, with the three runs and their exit codes pasted into the description.</div>
</div>
<p>The expected results come from running a reference solution on the sample file in the lab image on 15 December 2026; the reference code is kept in the build record, not on this page.</p>
'''

S11 = scen('Insurance', 'The rounding rule nobody wrote down',
           'an insurer rebuilt its premium calculation in Python, replacing a spreadsheet. The developers used Decimal throughout, as the money rules said, and quantized each premium to the penny.',
           'the new figures were exact, because no floats were involved anywhere.',
           'the policy wording said premiums are rounded half up; <code>quantize</code> was called without a rounding rule, so Python used its default, half to even. Every premium ending in exactly half a penny went down instead of up (184.625 became 184.62, not 184.63). A customer who checked their schedule by hand complained to the regulator\'s complaints service.',
           'about one premium in 200 a penny low; 14 months of renewals to recalculate; letters to every affected customer.',
           'exact arithmetic is not enough: the rounding rule is part of the requirement. Name it in the specification and pass it to every <code>quantize</code> call, and test a value that ends in exactly half a unit.') + \
    scen('Telecoms', 'One letter wrong',
         'a developer at a telecoms company added a date-parsing library to an internal tool, typing the install command from memory. The tool passed its tests and went to the build server.',
         'the new dependency was the popular library the developer intended.',
         'the name was one letter different: a typosquatted package that worked like the real one and also sent the build server\'s environment variables, including a deployment token, to an outside address. The company\'s security team found it from an alert on unusual outbound traffic.',
         'one character; one token exposed for six days before it was revoked; every service built on that server rebuilt and its secrets rotated.',
         'add dependencies deliberately, by checking the package page, and install only from a reviewed lock file with hashes; restrict what build servers can reach and what secrets they hold.') + \
    scen('Higher education', 'The figures changed when someone else ran them',
         'a university\'s planning analyst kept the monthly capacity calculation in a Python notebook, a document of code cells run one at a time. A colleague re-ran it during the analyst\'s leave.',
         'the notebook was the record of the calculation, so running it again would give the same answer.',
         'the analyst had, months earlier, run a cell that filtered out cancelled applications and then deleted it; its effect lived on in the notebook\'s memory, not in its cells. Run from the top in a fresh session, the notebook counted cancelled applications again, and the capacity figure rose by 6%.',
         'one deleted cell; a figure 6% too high in one month\'s report; a week to find why.',
         'a notebook\'s results depend on the order its cells were run, not only on what they contain. Restart and run all cells before trusting a result, and move a calculation that has become a process into a script with a <code>main()</code>.')

S12 = myth('A virtual environment is a kind of container or virtual machine.',
           'It is only a folder with its own Python executable and installed packages, linked to a base Python on the same machine. It isolates libraries, not the operating system, files or network. Containers (P01-T04) and virtual machines isolate much more.') + \
    myth('requirements.txt is a lock file.',
         'Only if every line pins an exact version, ideally with hashes, including indirect dependencies. A file listing names such as <code>requests</code> installs whatever is newest on the day.') + \
    myth('pip freeze lists only the packages my code imports.',
         'It lists every package installed in the environment: direct dependencies, their dependencies, and any tools installed there, such as a test runner. Freeze from a clean venv that holds only what the project needs, or use a lock tool that works from the project file.') + \
    myth('A virtual environment has to be activated before it can be used.',
         'Activation only puts the venv\'s <code>bin</code> folder first on <code>PATH</code> for the current shell. Running <code>.venv/bin/python</code> directly uses the venv fully, which is how a scheduler or a container should run it.') + \
    myth('uv installs from a different place than pip, so it is a different ecosystem.',
         'Both install the same packages from PyPI and read the same <code>pyproject.toml</code>. uv is a different installer and project manager; a uv project can still be installed with pip.')
