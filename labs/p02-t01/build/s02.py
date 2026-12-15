from kit import *

S02 = '''<p>Every application an architect designs, reviews or inherits is written in some language and runs on some runtime, and that choice quietly sets the hosting options, the start-up behaviour that autoscaling depends on, the memory every copy pays for, the runtime that must be patched within 14 days of a critical or high-risk fix under Cyber Essentials (the UK government-backed security certification, Section 09), and the libraries that need the same discipline even where the scheme does not reach them, the licences that may be owed, and the people who can be hired to look after it. It is usually made by whoever writes the first line of code, and rarely written down as a decision.</p>
<p>The failures are expensive and slow to surface: a supplier's Java service that times out every morning when the platform scales it from zero, an inherited portal on a runtime that went out of support last month and now fails an assessment, a council left with services in a language none of its developers know. Being able to open a repository, say how it is built and run, and state what its stack implies is how an architect catches these before they are designed in.</p>
'''

S03 = '''<ol>
<li><strong>What runtime and version does this need, and until when is that version supported?</strong> The support end date is a delivery date for an upgrade.</li>
<li><strong>How long does it take to start, and how much memory does each copy hold?</strong> These decide whether it can scale to zero, how fast it can scale out, and what each copy costs.</li>
<li><strong>How many dependencies does it have, and who keeps them current?</strong> The number is less important than the owner.</li>
<li><strong>Where is it configured, and what overrides what?</strong> Most "it works in test" problems are configuration precedence.</li>
<li><strong>Who will maintain it in three years?</strong> A stack the organisation cannot hire for is a risk however good the code is.</li>
</ol>
<p>The beginner's mistake is to argue about which language is "fastest" or "best". Experienced architects treat the language as a long-lived commitment of skills, licences, patching and hosting, and judge it on those, usually preferring the stack the organisation already runs well unless there is a stated reason to add another.</p>
<div class="callout frame" id="expert-frame"><div class="clabel">Expert frame</div>
<p>A runtime is a kitchen and the source code is a recipe. Java and C# arrive as recipes already translated into the kitchen's own shorthand (bytecode); Python arrives in plain English and is translated each morning when the kitchen opens. The JIT compiler is the chef who notices which dishes are ordered most and preps them in advance, which is why the first orders of the day are slow. The libraries are bought-in ingredients, and the lock file is the order sheet that says exactly which supplier and batch.</p>
<p class="limit"><b>Where the analogy breaks:</b> a kitchen that opens slowly still serves the first customer eventually. A service that starts too slowly may be killed by its platform's health check before it ever serves anyone, and then started again, slowly, in a loop.</p>
</div>
'''

# ---------------------------------------------------------------- 04 worked examples
S04 = '''<h3 id="ex-read">Reading the .NET service as a stranger</h3>
<p>Suppose the .NET copy of hello meter reading arrives from a supplier with no documentation. The four questions of <a href="#c-reading">Reading an unfamiliar project</a> take a few minutes.</p>
<ol>
<li><strong>Runtime and build.</strong> <code>HelloMeter.csproj</code> says <code>Sdk="Microsoft.NET.Sdk.Web"</code> (an ASP.NET Core web project) and <code>&lt;TargetFramework&gt;net10.0</code>: .NET 10, the current LTS, supported to November 2028. The Dockerfile builds with <code>mcr.microsoft.com/dotnet/sdk:10.0</code> and runs on <code>aspnet:10.0</code>, the smaller image without the build tools.</li>
<li><strong>Entry point.</strong> The Dockerfile's <code>ENTRYPOINT ["dotnet", "HelloMeter.dll"]</code> starts the runtime with the program; <code>Program.cs</code> holds the top-level statements that run first.</li>
<li><strong>Dependencies.</strong> <code>dotnet list package</code> found none: everything comes from the shared framework, so the base image tag is the only thing to keep current.</li>
<li><strong>Configuration.</strong> <code>appsettings.json</code> exists, and the first lines the service logs show that it conflicts with something.</li>
</ol>
''' + block('appsettings.json · from the lab project', 'json', src('dotnet/appsettings.json', marks={'"Urls"': 1})) + \
    block('First log lines of the hello-dotnet container · real capture, 15 Dec 2026', 'shell',
          cap('c12_dotnet_warn.txt', marks={"Overriding HTTP_PORTS '8080'": 2}, all_out=True)) + \
    mtable([
        (1, '<code>"Urls": "http://0.0.0.0:8080"</code>', 'The project sets the listening address in its configuration file'),
        (2, '<code>Overriding HTTP_PORTS \'8080\'</code>', 'The <code>aspnet:10.0</code> base image already sets an environment variable, <code>ASPNETCORE_HTTP_PORTS=8080</code>. The <code>Urls</code> setting wins, and .NET warns that it has overridden the image\'s value. It wins because it is a different setting that ASP.NET Core ranks above <code>HTTP_PORTS</code>; an <code>ASPNETCORE_URLS</code> environment variable would still override the file. Today both say 8080, so nothing breaks; the day someone changes one of them, the service listens somewhere its platform is not looking (<a href="#f-port">Section 06</a>)'),
    ]) + '''
<p>The finding for the review is not a bug but a rule: the port should be set in one place, the platform's, and the line removed from <code>appsettings.json</code>. Reading the first log lines of an unfamiliar service is as useful as reading its code, because frameworks say at start-up what configuration they ended up with.</p>

<h3 id="ex-adr">A decision record: the stack for RVW's meter-reading API</h3>
<p>RVW's meter-reading API, built through this phase from P02-T09, needs a stack. It will run on Azure Container Apps, Microsoft's managed container platform, whose replicas are sized in virtual CPUs (vCPUs, P01-T01) and memory, as the next example explains. The decision is written as an <dfn class="term">architecture decision record (ADR)</dfn>, a short document that states a decision, its context and its consequences, so that the reasoning outlives the meeting (P05-T08 covers them in depth).</p>
''' + block('ADR-021 · RVW meter-reading API stack · illustrative', 'markdown', from_text('''# ADR-021: Python 3.15 and FastAPI for the meter-reading API
Status: Accepted, 15 December 2026
Context:
- Small API: submit and query readings for RVW's 1.9 million customers (the lab uses a 50,000-account sample); peak about 20 requests a second (an assumption to confirm).
- The data and AI work planned for P12 onwards is in Python; RVW's integration team uses C#.
- Hosting: Azure Container Apps, scaling with load (P04-T10).
Options considered: Python/FastAPI; C#/ASP.NET Core; Java/Spring Boot; TypeScript/Express.
Decision: Python 3.15 on python:3.15-slim, FastAPI and Uvicorn, dependencies locked.
Reasons:
- Measured at 1 CPU: start 0.58 s, 39 MiB. Memory fits 0.5 GiB; start-up at 0.25 vCPU to be re-measured before go-live (expected under about 2.5 s if it scales like the Java run).
- Shares a language with the data and AI work; the team will learn it in P02-T04.
Consequences:
- Two ecosystems to patch (Python and the integration team's .NET), each with an owner.
- One process uses one CPU; scale by replicas, not by larger containers.
- Python 3.15 is supported to October 2031; plan the upgrade before then.
- Re-measure start-up at 0.25 vCPU.
Rejected: Spring Boot (4.5 s start, 128 MiB) is not wrong, but adds a third ecosystem.''',
                                                                                          marks={'Context:': 1, 'Measured at 1 CPU': 2, 'Two ecosystems': 3, 'Rejected:': 4}, all_out=True)) + \
    mtable([
        (1, '<code>Context</code>', 'The facts that drive the choice: load, the skills the organisation already has, and the hosting platform. Without them a stack decision is a preference'),
        (2, 'Measured figures', 'The lab\'s start time and memory, with the CPU they were measured at. Start-up depends on CPU, so a 1-CPU figure is not yet evidence for 0.25 vCPU: the ADR says so and commits to measuring it. Numbers from a test of your own service beat benchmarks from the internet'),
        (3, '<code>Consequences</code>', 'What the organisation now has to do: patch an extra ecosystem, scale by copies, plan an upgrade by a date'),
        (4, '<code>Rejected</code>', 'Why the alternatives lost, stated fairly. A reviewer who prefers Java can see it was considered, and on what grounds'),
    ]) + '''
<p>Notice that the deciding reason is not speed: all four stacks answered a warm request within about 2 ms. It is the combination of start-up and memory (which fit the smallest allocation) and the skills the organisation is building. A different organisation, with forty Java developers and an existing Spring platform, would reasonably decide the other way and write equally sound consequences.</p>

<h3 id="ex-size">Sizing the hosting from the measurements</h3>
<p>Azure Container Apps runs each copy of a service, called a <dfn class="term">replica</dfn>, with a fixed pair of CPU and memory, such as 0.25 vCPU with 0.5 GiB or 0.5 vCPU with 1 GiB, and on its consumption plan bills each by the second. Using the register\'s UK South prices (1 December 2026, in US dollars because Azure rounds the per-second pound rates to zero, converted at £1 = US$1.30, illustrative):</p>
''' + table(['Allocation', 'Fits from the lab', 'One replica active all month (730 h)', 'One replica idle all month'], [
    ['0.25 vCPU, 0.5 GiB', 'Python, .NET, Node.js copies (under 40 MiB)', 'US$27.59 ≈ £21.23', 'US$7.88 ≈ £6.06'],
    ['0.5 vCPU, 1 GiB', 'The Spring Boot copy, with room for its heap to grow', 'US$55.19 ≈ £42.45', 'US$15.77 ≈ £12.13'],
    ['1 vCPU, 2 GiB', 'A real Spring Boot service that should start in seconds', 'US$110.38 ≈ £84.90', 'US$31.54 ≈ £24.26'],
]) + '''
<p>The arithmetic is per second: active vCPU at US$0.000034 and memory at US$0.000004 per GiB, so 0.25 vCPU with 0.5 GiB costs (0.25 × 0.000034 + 0.5 × 0.000004) × 2,628,000 seconds = US$27.59 a month. Idle replicas (running but not handling requests) are billed at US$0.000004 for both. The monthly free grant is ignored here because it is shared by everything in a subscription. The lab Java service would fit in 0.5 GiB, but halving its CPU from two to one roughly doubled its start-up, so at a quarter of a CPU it would probably take around four times the one-CPU figure (an extrapolation, not measured). It would usually be given more CPU to start quickly, which is what doubles its cost.</p>
'''

# ---------------------------------------------------------------- 05 decision
S05 = '''<ol>
<li><strong>Start from what the organisation already runs.</strong> List the ecosystems in production and who supports each. A new one needs a reason that outweighs another set of skills, images, pipelines and patches.</li>
<li><strong>Check the workload's shape.</strong> Data and AI work favours Python; a supplier platform or framework may dictate Java or .NET; a team writing a web front end and its API together may want TypeScript for both.</li>
<li><strong>Measure start-up and memory for the real service.</strong> If the platform will scale to zero or scale out under sudden load, start-up time is a requirement, not a detail.</li>
<li><strong>Pick an LTS (or equivalent) version</strong> and record its support end date in the decision record and the risk register.</li>
<li><strong>Check licences</strong> for the runtime distribution, not just the language: OpenJDK builds such as Temurin are free; Oracle JDK is free only for its current LTS and only until a published date, after which updates need a subscription.</li>
<li><strong>Record it as an ADR</strong> with the consequences someone will have to act on.</li>
</ol>
<p><em>Worked:</em> RVW plans 12 small integration services, each run as 2 replicas for resilience, so 24 replicas active all month. At 0.25 vCPU and 0.5 GiB each (the Python, .NET or Node.js copies) that is 24 × £21.226 = £509.43 a month. At 0.5 vCPU and 1 GiB each (the Spring Boot copy) it is 24 × £42.452 = £1,018.86, an extra £509.43 a month or £6,113 a year, before anyone has written a line of business logic. That is a real but modest sum for an organisation of RVW's size; the bigger cost of a third ecosystem is the people and patching, which the next sections price.</p>
'''

# ---------------------------------------------------------------- 06 fails
_ts = open(CAP + 'c04_node_ts.txt').read().split('\n')
TS_SHOWN = '\n'.join([l for l in _ts if not l.lstrip().startswith('at ')]).rstrip('\n')

S06 = fcard('f-ts', 'A TypeScript service runs in development, then fails to start when run directly by Node.js', 'Loud',
            '<p>The service starts with <code>npm run build</code> and <code>node dist/server.js</code>, but a developer\'s quicker <code>node src/server.ts</code> (or a container changed to run the source) exits at once with <code>SyntaxError: Named export \'Request\' not found</code>.</p>',
            '<p>Node.js 26 can run TypeScript files directly by <em>stripping</em> the type annotations, without checking them or rewriting imports. <code>Request</code> and <code>Response</code> are types, which do not exist in the JavaScript library at run time. <code>tsc</code> silently drops such imports; stripping leaves them in, and Node.js looks for them in vain.</p>',
            '<p>Run the file directly and read the first error line, as in the capture below. Look for named imports of types written without the word <code>type</code>.</p>',
            '<p>Mark type-only imports: <code>import type { Request, Response } from "express";</code>. The lab\'s source uses this form, and the same file then runs both ways.</p>',
            '<p>Decide one way to run TypeScript per service and use it everywhere. If you run sources directly, switch on the compiler option <code>verbatimModuleSyntax</code>, which makes <code>tsc</code> reject imports that would break under stripping, and keep <code>tsc</code> in the pipeline anyway, because stripping checks no types at all.</p>') + \
    block('node server.ts with the original import line · node:26-slim (Node.js 26.15.0) · real capture, 15 Dec 2026 (six stack-trace lines omitted)', 'shell',
          from_text(TS_SHOWN, marks={'import express, { Request, Response }': 1, "Named export 'Request' not found": 2, 'exit=1': 3})) + \
    mtable([
        (1, '<code>import express, { Request, Response }</code>', 'The import as first written: one value (<code>express</code>) and two types mixed together'),
        (2, '<code>Named export \'Request\' not found</code>', 'Node.js loads Express, a CommonJS module (the older JavaScript module format), and finds no export with that name, because it is a TypeScript type, not code'),
        (3, '<code>exit=1</code>', 'The process stops before opening its port, so a platform would report a failed start, not a failing request'),
    ]) + \
    fcard('f-probe', 'A Spring Boot service restarts in a loop at half a CPU', 'Loud',
          '<p>A Java service that starts in a few seconds on a developer\'s machine never becomes ready on the platform. Its replicas restart every few seconds, and the log stops part-way through Spring\'s start-up each time, with no error from the program.</p>',
          '<p>The platform\'s health check (P01-T14) kills the container before it has started. In the lab a Spring Boot service needed 4.5 s to answer with a whole CPU, and would need roughly twice that at 0.5 vCPU (extrapolated from the one- and two-CPU runs). The liveness probe was set to begin after 3 seconds and to restart the container after three failed checks a second apart, so the platform gave up at about 6 seconds.</p>',
          '<p>Compare the probe\'s settings (initial delay, period, failure threshold) with the <code>Started … in N seconds</code> line from a run at the production CPU allocation; the platform\'s system log shows the probe failures and restarts.</p>',
          '<p>Add a startup probe, which holds back the liveness probe until the service has started, sized from the measured start-up with a margin (for example 30 seconds for a 9-second start), or give the service more CPU.</p>',
          '<p>Measure start-up at the production CPU allocation and set the probes from that figure in the design. Where a service also scales to zero, P01-T04\'s telemetry API shows the other half of the cost of a slow start.</p>') + \
    fcard('f-oom', 'A Java service is killed with exit code 137 although its heap is nowhere near full', 'Intermittent',
          '<p>Under load the container restarts; the platform reports exit code 137 (P01-T03) or "OOMKilled", meaning killed for exceeding its memory limit. The JVM\'s own heap graphs show plenty of space free.</p>',
          '<p>Someone set the heap to the container limit, for example <code>-Xmx512m</code> (the maximum heap size) in a 512 MiB container. P01-T01 showed the out-of-memory kill itself; the lesson here is that heap is not process memory. The JVM also needs memory outside the heap: compiled code, class metadata, a stack for each of its threads (29 in the lab service) and network buffers. Once the heap fills towards its maximum, heap plus the rest exceeds the limit, and the kernel kills the process.</p>',
          '<p><code>docker inspect</code> shows <code>"OOMKilled": true</code>; the heap setting equals or nearly equals the memory limit.</p>',
          '<p>Size the heap as a share of the limit with <code>-XX:MaxRAMPercentage</code> (75% is common) and leave the rest for the JVM.</p>',
          '<p>Set runtime memory settings relative to the container limit, never as a fixed number copied from a virtual machine. The same applies, less sharply, to .NET (<code>GCHeapHardLimitPercent</code>) and Node.js (<code>--max-old-space-size</code>).</p>') + \
    fcard('f-port', 'The platform marks a healthy .NET service as failing because it listens on the wrong port', 'Loud',
          '<p>After a configuration change, new replicas never become ready; the platform\'s health probe reports connection refused on port 8080, though the service\'s log says it is listening.</p>',
          '<p>The port is set in two places, as in the <a href="#ex-read">worked example</a>: the image\'s <code>ASPNETCORE_HTTP_PORTS</code> and the project\'s <code>Urls</code>. Someone changed <code>Urls</code> to 5000; it overrides the image, so the service listens on 5000 while the platform probes 8080.</p>',
          '<p>Read the service\'s <code>Now listening on:</code> log line and compare it with the platform\'s target port; look for the <code>Overriding HTTP_PORTS</code> warning.</p>',
          '<p>Remove the port from <code>appsettings.json</code> and set it once, in the platform\'s configuration.</p>',
          '<p>For every service, write down which configuration sources exist and which wins (file, environment variable, command line), and keep each setting in exactly one of them.</p>') + \
    fcard('f-lock', 'Rebuilding the same commit produces a service that behaves differently', 'Silent',
          '<p>A service rebuilt to apply an operating-system patch starts returning a subtly different error format, or fails tests it passed last month. No code changed.</p>',
          '<p>The project has a manifest with version ranges and no lock file, or its build ignores the lock file (<code>npm install</code> instead of <code>npm ci</code>, <code>pip install</code> from unpinned requirements). The rebuild resolved newer versions of transitive dependencies than the last one.</p>',
          '<p>Compare the installed versions in the old and new images: <code>pip list</code>, <code>npm ls --all</code> or the Maven tree. Any difference with no matching commit is drift.</p>',
          '<p>Commit a lock file and build only from it: <code>npm ci</code>, <code>pip install -r requirements.txt</code> with exact pins (P02-T04), exact versions in <code>pom.xml</code>, <code>packages.lock.json</code> in .NET.</p>',
          '<p>Make dependency upgrades deliberate changes, each in its own commit with its own test run, rather than a side effect of rebuilding.</p>')

# ---------------------------------------------------------------- 07 antipatterns
S07 = ap('Ship the build tools', 'Running the SDK image in production',
         'the image that built the program is fine to run it; one Dockerfile stage is simpler.',
         'the .NET SDK image is a 357 MB download against 98 MB for the runtime-only <code>aspnet:10.0</code> image, 3.6 times as much to pull on every scale-out, and it puts compilers and package tools inside the running container where an attacker could use them. The same holds for the JDK against the JRE (156 MB against 122 MB compressed) and for Node.js images that keep development dependencies (78 packages against 65 in the lab).',
         'build in one stage and run in another, as the Java, .NET and Node.js Dockerfiles in the lab do (the Python one installs its packages in a single stage, so pip stays in the image); P07-T07 builds images properly.') + \
    ap('Stack sprawl', 'A new language for every team or supplier',
       'each team should use what it knows best; the services talk over HTTP, so the language behind each does not matter.',
       'four ecosystems mean four sets of base images, pipelines, dependency scanners and upgrade plans. With roughly one runtime upgrade per ecosystem a year plus monthly patch releases, with monthly patch releases in each ecosystem, one ecosystem means 12 patch cycles a year across all of RVW\'s services, and four mean 48, plus four annual runtime upgrades, and four separate pools of skills when someone leaves. The cost is in people, which no hosting bill shows.',
       'set a short list of supported ecosystems (often two: one for data and scripting, one for services) and require an ADR to add one.') + \
    ap('Licence by default', 'Installing Oracle JDK because it is "the" Java',
       'Java is free, and the Oracle JDK that was free when installed stays free.',
       'Oracle JDK updates for Java 8, 11, 17 (from 17.0.13) and 21 (from 21.0.13, October 2026) in commercial production need a Java SE Universal Subscription, priced on the whole organisation\'s employee count, not on how much Java runs; Java 25 is free under Oracle\'s no-fee terms only until September 2028. On Oracle\'s pricing of 8 October 2026, an organisation of 1,500 employees pays US$10,000 for the first 500 plus US$147.20 for each of the next 1,000: US$157,200, about £120,923 a year, for software it could have run free.',
       'use an OpenJDK build such as Eclipse Temurin, Microsoft Build of OpenJDK or Amazon Corretto, and find existing Oracle JDK installations in the estate before Oracle\'s licence auditors do.')

# ---------------------------------------------------------------- 08 assess
S08 = '''<p>The most common real task is assessing an application someone else built: a supplier's delivery, an inherited system, a proposal. These steps answer the topic's outcome: how it is built and run, where its configuration and entry point are, and what its stack implies.</p>
<ol class="diag">
<li><p class="dq">What runtime and version does it need?</p>The Dockerfile's <code>FROM</code> lines and the build file (<code>&lt;java.version&gt;</code>, <code>&lt;TargetFramework&gt;</code>, <code>requires-python</code>, <code>engines</code>)<p class="dread"><b>Judge:</b> an LTS or currently supported version, with a support end date at least as far away as the system's planned life or an upgrade planned before it. A version that is out of support today is a finding, not a note.</p></li>
<li><p class="dq">How is it built, and is the build repeatable?</p>The build file, a wrapper such as <code>mvnw</code>, the Dockerfile's stages, and whether a lock file is committed and used<p class="dread"><b>Judge:</b> one documented build command; a lock file used by that command; separate build and runtime images.</p></li>
<li><p class="dq">What starts it?</p><code>ENTRYPOINT</code> or <code>CMD</code>, then the <code>main</code> method, <code>Program.cs</code>, the <code>start</code> script or the server's command line<p class="dread"><b>Read:</b> the entry point tells you which framework is in charge and where to look next for routes and configuration.</p></li>
<li><p class="dq">What does it depend on?</p><code>mvn dependency:tree</code>, <code>dotnet list package --include-transitive</code>, <code>npm ls --all</code>, <code>pipdeptree</code>, or the supplier's SBOM<p class="dread"><b>Judge:</b> the count, any libraries already known to be unmaintained, and above all who will update them and how often.</p></li>
<li><p class="dq">Where is it configured, and what overrides what?</p>Configuration files, environment variables in the Dockerfile and the platform, and the first lines the service logs at start-up<p class="dread"><b>Judge:</b> each setting in one place; no secrets in files; the precedence written down.</p></li>
<li><p class="dq">How fast does it start and how much memory does it hold?</p>Run it with the production CPU and memory allocation; time it to its first successful answer; read <code>docker stats</code> idle and under load<p class="dread"><b>Judge:</b> against the platform's scaling plan, and the allocation that the measurement implies, priced per replica.</p></li>
<li><p class="dq">What does it cost in licences and skills?</p>The runtime distribution, the libraries' licences, and the organisation's list of supported ecosystems<p class="dread"><b>Judge:</b> no paid runtime unless budgeted; an ecosystem the organisation can staff, or an ADR saying how it will.</p></li>
</ol>
'''

# ---------------------------------------------------------------- 09 security, cost, compliance
S09 = '''<p><strong>Security.</strong> Every dependency is code that runs with the service's permissions, so the dependency tree is the attack surface: the lab's npm copy runs 65 packages that nobody on the team chose. Keep transitive dependencies patched through a scanner that reads the lock file, and generate an SBOM at build time (P07-T06). Runtime base images need the same care: the Python image moved from 3.15.2 to 3.15.3 between 1 and 15 December 2026, and only images that are rebuilt pick up such fixes. Run as a non-root user (every lab Dockerfile has <code>USER 10001</code>, as in P01-T04), and never ship build tools in the runtime image. Package names can be faked to trick people into installing malicious code; P02-T11 returns to this with AI assistants, which sometimes invent package names.</p>
<p><strong>Cost.</strong> The runtime decides the memory and CPU each replica needs and whether it can scale to zero, and those set the hosting bill: in the worked example, £509.43 a month more for 24 Spring Boot replicas than for the same number of the lighter stacks. Licences can dwarf hosting: Oracle JDK 17 or 21 updates for a 1,500-employee organisation cost about £120,923 a year, against nothing for an OpenJDK build. People are usually the largest cost of all, and an extra ecosystem multiplies the skills a team must keep.</p>
<p><strong>Compliance.</strong> Cyber Essentials v3.3 (applying to assessments started from 27 April 2026) requires software in scope to be licensed and supported, removed when it becomes unsupported, and updated within 14 days of a fix for a critical or high-risk vulnerability. A runtime past its support end date, such as .NET 8 after 10 November 2026 or Node.js 18 after April 2025, therefore fails the scheme. Bespoke application code and its bundled libraries are outside the scheme\'s scope, so their patching needs its own rule, typically the same 14 days for critical and high-risk fixes, written into the organisation\'s policy (P07-T06). Open-source licences need checking as well: the four runtimes here are free (OpenJDK under the GNU General Public License (GPL) version 2 with the Classpath Exception, which lets programs run on it without themselves becoming GPL, .NET and Node.js under the MIT licence, Python under the Python Software Foundation licence), but libraries carry their own licences, and some, such as the GPL, place conditions on software that is distributed to others.</p>
'''

# ---------------------------------------------------------------- 10 project
S10 = '''<div class="project"><span class="tag">Project · 75 minutes · £0</span>
<h3 id="proj">Read, build and run an unfamiliar Java project, and write its stack card</h3>
<p class="pmeta">Needs: Git (P02-T02 teaches it; here you only need <code>git clone</code>) and a terminal, plus Docker for steps 8 and 9. The project is Spring PetClinic, a sample application the Spring team maintains as a reference: a real codebase of a realistic size that you did not write.</p>
<ol class="psteps">
<li>Clone it and record exactly what you are reading: <code>git clone https://github.com/spring-projects/spring-petclinic.git</code>, then <code>cd spring-petclinic</code> and <code>git log -1 --format="%h %cs"</code>. The page's capture below was taken at commit <code>3be767b</code> of 14 December 2026; yours will be newer, and some details may differ.</li>
<li>List the top level with <code>ls</code>. Note that there are two build systems, Maven (<code>pom.xml</code>, <code>mvnw</code>) and Gradle (<code>build.gradle</code>, <code>gradlew</code>). Decide which you would treat as authoritative, and how you would check (the project's <code>README.md</code> introduction and the continuous-integration files under <code>.github/workflows</code>).</li>
<li>Find the entry point: <code>grep -rl "static void main" src/main</code>. Open the file it names and note the annotation on the class.</li>
<li>Find the configuration: <code>ls src/main/resources</code>. Open <code>application.properties</code> and the two <code>application-*.properties</code> files. Note which database is used by default and how the other profiles are chosen.</li>
<li>Find the runtime version and framework: <code>grep -E "&lt;java.version&gt;|&lt;artifactId&gt;spring-boot-starter-parent" -A1 pom.xml</code>. Compare the Java version it needs with the current LTS (Java 25).</li>
<li>Count and list the direct dependencies: <code>grep -c "&lt;dependency&gt;" pom.xml</code>, then read the <code>&lt;artifactId&gt;</code> lines. Mark which are only for tests and which are database drivers.</li>
<li>Read <code>application.properties</code> once more with a reviewer's eye. Find the line that exposes every management endpoint (Spring Boot Actuator\'s monitoring and control URLs, such as health and environment details) and the comment beside it, and write down what you would require before this ran in production.</li>
<li>Build it, running its tests: <code>docker run --rm -v "$PWD":/w -w /w eclipse-temurin:25-jdk ./mvnw -B package</code>. The wrapper downloads Maven, then Maven downloads the libraries; allow several minutes the first time. Note the test count and the size of the <code>.jar</code> file in <code>target/</code>.</li>
<li>Run it one container at a time, first with one CPU and then with two: <code>docker run --rm --cpus=1 --memory=1g -p 8080:8080 -v "$PWD/target":/t eclipse-temurin:25-jre java -jar /t/spring-petclinic-4.0.0-SNAPSHOT.jar</code> (check the file name in <code>target/</code>). Read the <code>Started PetClinicApplication in N seconds</code> line, open <code>http://localhost:8080</code>, and in a second terminal read its memory with <code>docker stats --no-stream</code>. Stop it with <kbd>Ctrl</kbd>+<kbd>C</kbd>, then repeat with <code>--cpus=2</code>.</li>
<li>Write the stack card (deliverable below), then delete the clone and remove the two images with <code>docker image rm eclipse-temurin:25-jdk eclipse-temurin:25-jre</code> if you no longer need them.</li>
</ol>
''' + block('Steps 1–6 at commit 3be767b · real capture, 15 Dec 2026', 'shell',
            cap('c14_petclinic.txt', marks={'3be767b 2026-12-14': 1, 'build.gradle': 2, 'PetClinicApplication.java': 3,
                                            'application-mysql.properties': 4, '<java.version>17': 5, '23': 6})) + \
    mtable([
        (1, '<code>3be767b 2026-12-14</code>', 'The commit you read. A finding about code is only reproducible if it names the version'),
        (2, '<code>build.gradle</code> beside <code>pom.xml</code>', 'Two build systems for one project: both must be kept in step, and a reviewer should ask which one the pipeline uses'),
        (3, '<code>PetClinicApplication.java</code>', 'The only class with a <code>main</code> method: the entry point'),
        (4, '<code>application-mysql.properties</code>', 'A Spring profile. The default configuration uses H2, an in-memory database; the <code>mysql</code> and <code>postgres</code> profiles switch to real databases'),
        (5, '<code>&lt;java.version&gt;17</code>', 'The minimum Java version, two LTS releases behind 25, on Spring Boot 4.2.0. It needs Java 17 or later, so it runs on 25, which is what you would deploy it on'),
        (6, '<code>23</code>', '23 matches, two of them inside the Checkstyle plugin\'s own dependencies: 21 direct dependencies of the program'),
    ]) + \
    block('Steps 8 and 9 at commit 3be767b · docker run options shortened (-d, --rm, the port and the volume), the Started line taken from docker logs, one container at a time · real capture, 15 Dec 2026', 'shell',
          cap('c15_petclinic_build.txt', marks={'Tests run: 84': 6, '66818765': 7}) + cap('c16_petclinic_run.txt', marks={'in 14.388 seconds': 8, '268MiB': 9, 'in 6.723 seconds': 10})) + \
    mtable([
        (6, '<code>Tests run: 84 … Skipped: 4</code>', 'The project\'s own tests ran during the build. The four skipped tests need Docker inside the build container to start real MySQL and PostgreSQL databases'),
        (7, '<code>66818765</code>', 'A 67 MB jar holding 93 library jars, against 34 for the hello-meter service: a realistic Spring application carries a data layer, templates, caching and validation'),
        (8, '<code>in 14.388 seconds (process running for 15.442)</code>', 'With one CPU, about 15 s before it can answer: more than three times the hello-meter service\'s figure, because there is more to scan and wire'),
        (9, '<code>268MiB</code>', 'Memory after 200 requests: the class of service that needs a 0.5 or 1 GiB allocation, not 0.25'),
        (10, '<code>in 6.723 seconds (process running for 7.23)</code>', 'With two CPUs, less than half the time, confirming that Spring Boot start-up is CPU-bound'),
    ]) + '''
<div class="deliv"><b>Deliverable:</b> a one-page stack card for PetClinic: the commit read; language, runtime and version, and the support end date of the version you would run; build command and artefact; entry point; configuration files, profiles and what overrides them; direct dependencies by purpose (web, data, cache, test); two findings for a design review (the exposed management endpoints and the two build systems are a start); and what the stack implies for hosting, from your own start-up and memory measurements against this page's.</div>
</div>
<p>Steps 1 to 9 were run for this page on 15 December 2026. The build and run above used the commands in steps 8 and 9, with the sandbox's proxy settings added (a build-environment detail, not a learner step).</p>
'''

# ---------------------------------------------------------------- 11 scenarios
S11 = scen('Health', 'The cloud-ready application that needed Windows',
           'an NHS trust bought a clinical correspondence system from a supplier who described it as ".NET, container-ready". The trust\'s platform team planned to host it on its Linux container platform beside its other services.',
           'a packaging problem: the supplier had not yet published a Linux image.',
           'the system was built on .NET Framework 4.8, the older Windows-only runtime, not on modern .NET. It could run only on Windows Server, in a Windows container or a virtual machine, and could not move to Linux without the supplier porting it.',
           'three Windows virtual machines in place of Linux containers; at the Windows licence premium on a D4s_v5 from P01-T03 (£102.42 a month each), £3,687 a year more, plus a separate patching process for the trust\'s first Windows container host.',
           '".NET" names two different runtimes. Ask which one, and ask for the target framework from the project file, before a hosting design assumes Linux.') + \
    scen('Public sector', 'The services nobody in the council could maintain',
         'a council\'s digital team of eight C# developers took over three citizen-facing services a supplier had built in TypeScript on Node.js. The supplier\'s contract ended and the services ran without change for over a year.',
         'the services were stable, so they needed no attention.',
         'they ran on Node.js 18, which went out of support at the end of April 2025, and their 600-odd npm dependencies had not been updated. Nobody in the team could judge whether an upgrade was safe, so nobody made one, and the council\'s Cyber Essentials assessment flagged the unsupported runtime.',
         'three services, one runtime out of support, a 14-day update rule the team could not meet in an unfamiliar ecosystem, and a re-procurement to bring the supplier back for the upgrade.',
         'a stack is a skills commitment for the life of the service. When a supplier builds in an ecosystem the owner does not staff, the contract needs a support and upgrade plan, or the owner needs a plan to hire or train.') + \
    scen('Utilities', 'Eight threads and one busy CPU',
         'a water company\'s telemetry decoder, a Python service on a 4 vCPU container, had to reprocess a two-day backlog from 3,500 pressure loggers after an outage: 3,500 × 96 readings a day × 2 days = 672,000 binary frames at about 2 ms of CPU each.',
         'the decoder was slow because it handled one frame at a time, so the team gave it a pool of eight threads.',
         'CPython runs Python code in one thread at a time (the GIL), so the eight threads took turns on one CPU. The container\'s CPU graph sat at 25%: one of four vCPUs busy. The backlog still took 672,000 × 2 ms = 1,344 s, about 22 minutes, with readings for the leakage team arriving late throughout.',
         'with four worker processes, each taking a quarter of the frames, the same backlog took about 336 s, under six minutes, on the same 4 vCPUs.',
         'P01-T01 showed that more cores help only work that can run in parallel; this is the language-level version. In CPython, threads help with waiting (network, disk) but not with computation, and CPU stuck at one core\'s share is the sign. Use processes or replicas for CPU-bound Python; for the JVM and .NET, threads in one process do use more CPUs.')

# ---------------------------------------------------------------- 12 misconceptions
S12 = myth('Python is interpreted, so it is never compiled.',
           'CPython compiles every module to bytecode before running it, and caches the result in <code>__pycache__</code>; the lab\'s capture shows the instructions. What Python lacks is a separate build step and a type check, not compilation.') + \
    myth('TypeScript\'s types protect the program while it runs.',
         'Types are checked by <code>tsc</code> and then erased; the JavaScript that runs has none. Data arriving from a request or a file is whatever it is, so it must still be validated at run time, with a schema library or explicit checks.') + \
    myth('The fewer dependencies a service has, the less there is to patch.',
         'The lab\'s .NET copy had no packages at all, yet its web framework, ASP.NET Core, still needs every security fix; it arrives through the runtime image instead of the lock file. The work moves, it does not vanish. Count what a service runs, framework and runtime included, and make sure each part has an owner and a route for updates.') + \
    myth('Java is slow.',
         'Java starts slowly, especially with a framework like Spring Boot, but once warm its requests in the lab were within a fraction of a millisecond of the others (median 2.05 ms against Python\'s 1.81 ms). On heavy computation a warmed JVM is generally much faster than CPython, though this lab did not measure that. Judge start-up and steady-state speed separately.') + \
    myth('The newest release is the best choice for production.',
         'The newest release may be a short-support one: Java 27 is supported only until March 2027 by Temurin, while Java 25 LTS is supported for years; .NET 11 is a two-year release beside .NET 10 LTS. Production usually wants the newest LTS, upgraded on a plan.')
