from kit import *

S02 = '''<p>Most integrations between systems are, in the end, a piece of code that calls an API: a nightly job that pulls readings, a service that looks up a customer, a script a supplier wrote to send RVW a file. That code is often written quickly, tested against a healthy service on a quiet afternoon, and then runs unattended for years. The way it behaves when the other side is slow, failing, busy or changing decides whether an incident stays small. A client with no timeout turns a slow dependency into a hung job. A client that retries everything at once turns a brief failure into an outage. A client that reads only the first page, or treats an error as an empty result, produces wrong numbers with no alarm at all.</p>
<p>An architect rarely writes this code, but specifies it, reviews it and answers for it. The decisions on this page (timeouts, retries, paging, error handling, request IDs) belong in interface agreements and design reviews, and the numbers behind them (how many pages, how long each call may take, how much load a retry adds) are the ones a design authority will ask about. They are also the first things to check in a supplier\'s code, and among the most common findings.</p>
'''

S03 = '''<ol>
<li><strong>What is the longest this call may take, in total?</strong> Every timeout and retry must fit inside the caller\'s own limit.</li>
<li><strong>Which failures can succeed if repeated, and is repeating them safe?</strong> The retry contract, applied in code, with idempotency keys for writes.</li>
<li><strong>What happens to the service when every client retries at once?</strong> Backoff, jitter and a budget, sized for an outage as well as a blip.</li>
<li><strong>How does the client know it has every record?</strong> The end-of-data signal, and what happens when data changes during the read.</li>
<li><strong>When it fails, what will we see, and can the provider find the call?</strong> A clear error, a non-zero exit and a request ID in both logs.</li>
</ol>
<p>The beginner\'s mistake is to test the happy path, see the data arrive and move on. Experienced architects ask the mock-shaped questions: what if this call hangs, what if the 40th page fails, what if the provider starts answering 429, what if a record is added while we read? If the code has no answer, it will find one in production.</p>
<div class="callout frame" id="expert-frame"><div class="clabel">Expert frame</div>
<p>Calling an API is like phoning a busy office for a long list of figures. You hang up if nobody answers after a set number of rings (a timeout). If the line is engaged you try again later, waiting longer each time and not at the same moment as everyone else (backoff with jitter). If they say "ring back at three", you ring at three (<code>Retry-After</code>). You do not ring forty times while their phones are down (a budget). You write down the reference number they give you (a request ID). And you keep asking "is there more?" until they say no (pagination).</p>
<p class="limit"><b>Where the analogy breaks:</b> on the phone you hear whether your order was taken. An HTTP client that times out does not know whether the server did the work, which is why repeated writes need idempotency keys, and why thousands of programs, unlike a few people, can synchronise their retries into a flood.</p>
</div>
'''

S04 = '''<h3 id="ex-size">Sizing a bulk read</h3>
<p>RVW\'s billing partner proposes to read every reading each night through the readings API, from its platform in Azure North Europe. P01-T08 gives the median round trip from there to UK South as 12 ms; assume the API takes 25 ms to produce a page (illustrative). For the 2,000,000-reading sample set in RVW\'s data model, pages × round trips gives:</p>
''' + table(['Design', 'Requests', 'Time per request', 'Total'], [
    ['Pages of 100, one reused connection', '20,000', '12 + 25 = 37 ms', '740 s, 12.3 minutes'],
    ['Pages of 100, a new HTTPS connection each time', '20,000', '3 round trips + 25 = 61 ms', '1,220 s, 20.3 minutes'],
    ['Pages of 50, reused connection', '40,000', '37 ms', '1,480 s, 24.7 minutes'],
    ['Pages of 100, API limit of 10 requests a second', '20,000', 'at least 100 ms', '2,000 s, 33.3 minutes'],
], cls='tw wide') + '''
<p>The last row decides it: the rate limit, not the network, sets the floor, and the partner\'s code can do nothing about it except stay within it. The architect\'s options are to agree a higher limit for this client, offer larger pages (2,000 pages of 1,000 at 120 ms is under 5 minutes), read only what changed since the last run (Section 07), or recognise that a nightly copy of everything is a bulk file transfer, not an API call, and send it as a compressed file in the format agreed in P02-T05. All four are interface decisions, and none is visible from the code.</p>

<h3 id="ex-deadline">Fitting retries inside a deadline</h3>
<p>RVW\'s account-summary endpoint has a 20-second deadline of its own, set from the timeout chain in front of it (P01-T12), and almost all of its time is one call to the meter-data API for the customer\'s readings. The developer has used the page\'s <code>retrying.py</code> with its defaults: four attempts, a 5-second read timeout, waits up to 0.5, 1 and 2 seconds. In the worst case, every attempt times out: 4 × 5 + 3.5 = 23.5 seconds, longer than the deadline, so the endpoint\'s own timer fires while the client is still retrying, and the error the user sees says nothing about the meter-data API.</p>
<figure class="diagram" id="dg-deadline">
<svg viewBox="0 0 960 220" role="img" aria-labelledby="dgd-t dgd-d"><title id="dgd-t">Worst-case time of one call with retries, against a 20-second deadline</title><desc id="dgd-d">Two timelines. The first shows four attempts of 5 seconds each with waits of up to 0.5, 1 and 2 seconds between them, ending at 23.5 seconds, past a deadline marked at 20 seconds. The second shows three attempts of 4 seconds with waits of up to 0.5 and 1 second, ending at 13.5 seconds, inside the deadline.</desc>
<text class="svg-tm" x="10" y="38">Defaults</text>
<rect class="svg-box" x="110" y="20" width="160" height="30" rx="4"/><rect class="svg-box" x="286" y="20" width="160" height="30" rx="4"/><rect class="svg-box" x="478" y="20" width="160" height="30" rx="4"/><rect class="svg-acc" x="702" y="20" width="160" height="30" rx="4"/>
<text class="svg-tm" x="150" y="40">5 s</text><text class="svg-tm" x="326" y="40">5 s</text><text class="svg-tm" x="518" y="40">5 s</text><text class="svg-tm" x="800" y="40">5 s</text>
<text class="svg-tm" x="110" y="72">waits ≤ 0.5, 1, 2 s between attempts · worst case 23.5 s</text>
<text class="svg-tm" x="10" y="128">Revised</text>
<rect class="svg-box" x="110" y="110" width="128" height="30" rx="4"/><rect class="svg-box" x="254" y="110" width="128" height="30" rx="4"/><rect class="svg-box" x="414" y="110" width="128" height="30" rx="4"/>
<text class="svg-tm" x="150" y="130">4 s</text><text class="svg-tm" x="294" y="130">4 s</text><text class="svg-tm" x="454" y="130">4 s</text>
<text class="svg-tm" x="110" y="162">waits ≤ 0.5, 1 s · worst case 13.5 s, leaving 6.5 s to answer properly</text>
<path class="svg-line" d="M750 10 V180" stroke-width="2" stroke-dasharray="6 4"/><text class="svg-tb" x="700" y="200">deadline: 20 s</text>
<path class="svg-line" d="M110 185 H910" stroke-width="1"/><text class="svg-tm" x="104" y="210">0</text><text class="svg-tm" x="894" y="210">25 s</text>
</svg>
<figcaption>Scale: 32 pixels a second. The defaults run past the endpoint\'s own deadline; the revised settings fail inside it, so the endpoint can still return its own clear error.</figcaption>
</figure>
<p>The revised settings come from the deadline, not the other way round: three attempts, a 4-second read timeout (the meter-data API\'s 99th percentile is under 1 second, so 4 is generous), and waits up to 0.5 and 1 second. The worst case is 3 × 4 + 1.5 = 13.5 seconds, leaving time for the endpoint to answer with its own 503 and problem body. A more careful client passes the remaining time down and stops retrying when the next attempt could not finish before the deadline.</p>

<h3 id="ex-review">Reviewing a supplier\'s client</h3>
<p>A supplier\'s script that copies RVW readings into its system contains this function (invented for this example):</p>
<div class="code"><div class="code-head"><span>Supplier code under review · illustrative</span><span class="lang">python</span><button class="copy" type="button">Copy</button></div><pre><code><span class="out">def fetch_all():</span>
<span class="out">    out, page = [], 1</span>
<span class="out">    while True:</span>
<span class="out hl">        try:<span class="mk">1</span></span>
<span class="out hl">            r = requests.get(f"{BASE}/readings?page={page}&amp;api_key={KEY}")<span class="mk">2</span></span>
<span class="out">            data = r.json()</span>
<span class="out hl">        except Exception:<span class="mk">3</span></span>
<span class="out">            time.sleep(1)</span>
<span class="out">            continue</span>
<span class="out hl">        out += data.get("items", [])<span class="mk">4</span></span>
<span class="out hl">        if len(data.get("items", [])) &lt; 100:<span class="mk">5</span></span>
<span class="out">            break</span>
<span class="out">        page += 1</span>
<span class="out">    return out</span></code></pre></div>
''' + mtable([
    (1, 'No timeout', 'requests waits for ever by default: one hung connection stops the job. Fix: an <code>httpx.Client</code> with explicit timeouts, or <code>timeout=</code> on every requests call'),
    (2, 'Key in the URL', 'The key is written to every proxy and server access log on the way, and into any error message that prints the URL. Fix: send it in the header the API documents'),
    (3, 'Retry everything, for ever', 'A 401 or a parsing error is retried every second, without end; an outage is retried at full speed. Fix: retry only what can succeed, with bounded attempts, backoff and a budget'),
    (4, 'No status check', 'A 503\'s problem body has no <code>items</code>, so it adds nothing and is not noticed. Fix: <code>raise_for_status()</code> before reading the body'),
    (5, 'End decided by page length', 'Combined with 4, a single 503 ends the loop early and the function returns a partial list as if complete; and if the API ever caps pages below 100, it stops after one page. Fix: follow the API\'s own end signal, and prefer its cursor to page numbers'),
], head=('#', 'Finding', 'Why it matters, and the fix')) + '''
<p>None of these is visible in a demonstration against a healthy API. All five are visible in ten minutes of reading, which is why reviewing integration code is part of an architect\'s assurance work, not only a developer\'s.</p>
'''

S05 = '''<ol>
<li><strong>Start from the caller\'s deadline.</strong> Find the total time this call may take: the job\'s window, the request it serves, or the hop in front of it (P01-T12\'s timeout chain).</li>
<li><strong>Set connect and read timeouts from evidence:</strong> a short connect timeout, and a read timeout above the API\'s documented or measured slowest normal response. Add a total deadline where responses can be large or slow.</li>
<li><strong>Decide retries from the contract:</strong> which statuses and errors, how many attempts, backoff with jitter, honour <code>Retry-After</code>, idempotency keys for writes, and a budget for the whole client. Check that attempts × timeout + waits fits inside step 1.</li>
<li><strong>Choose the paging method the API offers best:</strong> cursor or <code>Link</code> where available; with offset, read in a stable order and de-duplicate. Loop on the API\'s end signal.</li>
<li><strong>Size the volume:</strong> pages × round trips, and requests against the rate limit. If the total does not fit the window, change the interface (bigger pages, changes only, a bulk file), not the client.</li>
<li><strong>Make failure visible:</strong> status checked, problem details logged, a request ID sent and logged, a non-zero exit or an exception, and no partial output presented as complete.</li>
</ol>
<p><em>Worked:</em> for the billing partner\'s nightly read in <a href="#ex-size">Section 04</a>, step 5 rules out the current interface (33 minutes against the rate limit at best), and the agreed design becomes a changes-only read with cursors, pages of 100, a client paced to 10 requests a second, and a monthly full reconciliation by file. Its retry settings follow step 3: four attempts with waits up to 0.5, 1 and 2 seconds add at most 3.5 seconds a call (1.75 seconds on average with full jitter), and six attempts would add up to 15.5 seconds, which a nightly job can afford and an interactive request cannot.</p>
'''

S06 = fcard('f-trickle', 'A call with a 5-second timeout takes minutes', 'Intermittent',
            'A job or endpoint that sets a timeout still overruns badly at busy times; the logs show the call completed, eventually, with no timeout error.',
            'The read timeout limits each wait for data, not the whole response. A server or proxy sending the body slowly (overloaded, buffering, or a very large response) keeps every gap short, so the timeout never fires. The lab\'s trickle took 23 seconds under a 5-second timeout.',
            'Log the call\'s total duration next to its timeout setting: durations far above it, with no timeout errors, are the signature. A capture or the server\'s log shows the response streaming slowly.',
            'Add a total deadline: stream and check the clock (<a href="#c-deadline">Section 01</a>), or cancel the call from outside; size it from the caller\'s own limit.',
            'Specify a total time per call, not just a timeout setting, in the client\'s design, and test against a slow-sending fault, not only a hung one.') + \
    fcard('f-firstpage', 'Totals are short by a round number, with no error', 'Silent',
          'An export or report has exactly 50, 100 or 1,000 records, or a multiple of them, where far more were expected. The job succeeded.',
          'The code read one page and never looked for the next. The response said there was more (a cursor, a next link or a total), but nothing fails when a client ignores it, so the job reports success.',
          'Compare the count with the API\'s own total or a count from the source; check the code for a loop on <code>next_cursor</code>, the <code>next</code> link or the total. The API\'s responses show more pages were offered.',
          'Loop until the API\'s end signal, as in <a href="#c-pages">Section 01</a>; re-run the affected exports.',
          'Test every paged read against data larger than one page, and reconcile counts against the source after bulk reads.') + \
    fcard('f-drift', 'Paged exports contain duplicates, and miss recent records', 'Intermittent',
          'Records appear twice in an export, or downstream totals are slightly high, and records created during the run are missing; it happens on busy days, never in testing.',
          'Offset paging over data that changes during the read. Each new record pushes the rest along, so the next page repeats records already seen, and records added at the front are never reached (135 duplicates and 140 misses in the lab).',
          'Count duplicate IDs in the output, and compare the run\'s time with the times records were created. A read on a quiet copy of the data comes out clean.',
          'Use the API\'s cursor if it has one; otherwise read oldest first, de-duplicate by ID and pick up late arrivals in the next run.',
          'Ask for cursor pagination in interface agreements for anything read in bulk, and test paging with records being added.') + \
    fcard('f-silent', 'A failed call produces an empty result and a green job', 'Silent',
          'A scheduled job reports success and exports zero records, or a dashboard shows zero for a period; the provider says it had an incident at that time.',
          'The code never checked the status code. An error\'s body, such as a 503\'s problem details, was read as data, and a default such as <code>.get("items", [])</code> turned it into an empty list.',
          'The job\'s log has no status codes or request IDs; the provider\'s log, or a re-run with the status printed, shows the 4xx or 5xx. The lab\'s first run of <code>errors.py</code> exported 0 readings and exited 0.',
          'Call <code>raise_for_status()</code> (or check the status) before reading the body; exit non-zero on failure; re-run the affected periods.',
          'Treat an empty result from a source that is never empty as an alert, and review every client for a status check before parsing.') + \
    fcard('f-429', 'A bulk read gives up on 429 while the API is healthy', 'Loud',
          'A long read fails part-way with 429 Too Many Requests; the provider\'s service is healthy, and a re-run fails at a similar point.',
          'The client\'s retry budget, or attempt limit, counted the waits the server asked for as failures. Rate limiting is the server pacing the client, not an outage, so a budget sized for outages runs out on a healthy, busy service (the first version of the lab\'s module stopped after seven pages).',
          'The log shows 429s with <code>Retry-After</code> waits, then a give-up from the budget, with no 5xx at all. The run\'s request rate is above the API\'s published limit.',
          'Exempt server-scheduled waits from the budget (with a cap on how long one wait may be), and pace the client to the published rate.',
          'Read the API\'s rate limits before writing a bulk client, pace to them, and test the client against a rate-limited mock.')

S07 = ap('Every page at once', 'Fetching pages in parallel to go faster',
         'pages are independent, so requesting fifty at once makes a bulk read fifty times quicker.',
         'the client now sends fifty times its request rate, meets the provider\'s rate limit within a second, and spends the run in 429s and retries; providers often block a key or an address that keeps doing it. Cursor paging cannot be parallelised at all, so the code is rewritten for offset paging and inherits its duplicates and misses.',
         'derive the concurrency from the published rate limit, not from what the client can manage; pace requests; and where a bulk read is still too slow, change the interface (bigger pages, changes only, a file), as in <a href="#ex-size">Section 04</a>.') + \
    ap('Everything, every night', 'Re-reading all the data on every run',
       'reading everything is simplest and always correct.',
       'the run time grows with the data, not with the change: RVW\'s 2,000,000 readings take at least 33 minutes at 10 requests a second (<a href="#ex-size">Section 04</a>) to pick up a few thousand new ones, using the provider\'s capacity and the rate limit for both parties every night.',
       'read only what changed since the last successful run, using a filter such as <code>updated_since</code> or a saved cursor, store that watermark (the point the last run reached) only after the run succeeds, and reconcile in full occasionally, by file if the volume is large.') + \
    ap('Retry until it works', 'A loop that never gives up',
       'the service will come back, so the job should keep trying until it does.',
       'the job never reports the outage, it holds its slot and its resources for hours, it retries errors that will never succeed (a revoked key, a 422), and when many copies run at once they add load exactly when the service is trying to recover.',
       'bound every call (attempts and a deadline), bound the run (a budget, then fail), raise an alert on failure, and let the scheduler run the job again later.')

S08 = '''<p>Reviewing code that calls an API, whether a supplier\'s or a team\'s own, an architect can work through it in this order.</p>
<ol class="diag">
<li><p class="dq">Where do the address and credential come from?</p>Configuration, environment variables, the secret store; every place a key appears<p class="dread"><b>Judge:</b> from configuration and a secret store, sent in a header, never in code, URLs or logs.</p></li>
<li><p class="dq">Is a client reused?</p>Where the client or session is created<p class="dread"><b>Judge:</b> one client per program or component, closed at the end, not one per call.</p></li>
<li><p class="dq">What are the timeouts, and the total?</p>Every call\'s <code>timeout=</code>, the client\'s defaults, the library in use<p class="dread"><b>Judge:</b> explicit connect and read timeouts; a total deadline that fits the caller\'s limit. No timeout with requests or <code>urllib</code> is a finding.</p></li>
<li><p class="dq">What is retried, how, and when does it stop?</p>The retry code or library configuration<p class="dread"><b>Judge:</b> only retryable outcomes; writes only with idempotency keys; backoff with jitter; <code>Retry-After</code> honoured; bounded attempts and a budget.</p></li>
<li><p class="dq">Does it read every page?</p>The paging loop and its exit condition<p class="dread"><b>Judge:</b> loops on the API\'s end signal, not page length; cursors where offered; tested with more than one page of data.</p></li>
<li><p class="dq">Is every status checked before the body is used?</p>Each call site<p class="dread"><b>Judge:</b> a status check before parsing; problem details and request IDs logged; failures exit non-zero; no partial output presented as complete.</p></li>
<li><p class="dq">Has it been run against failure?</p>Its tests, and any run against a mock with faults<p class="dread"><b>Judge:</b> evidence of runs against hangs, slow bodies, 429, 503 and changing data, not only a healthy service. P02-T07 turns these into automated tests.</p></li>
</ol>
'''

S09 = '''<p><strong>Security.</strong> API keys and tokens are credentials: keep them out of code, repositories, URLs and logs, and load them from a secret store in production (P04-T11), with each client given its own key so one can be revoked without breaking the others. Remember what logs record: httpx logs full URLs at INFO level, and an exception message may include the URL, so anything secret must travel in headers. Keep certificate verification on (P01-T13); turning it off to fix an internal call removes the protection on every call. Treat response data as untrusted input, and validate it before it reaches a database or a file (P02-T05, P02-T09). Retries and paging are also how a client can harm a provider: a client with no backoff or budget behaves, from the provider\'s side, much like a small denial-of-service attack.</p>
<p><strong>Cost.</strong> Requests cost money at both ends: compute on the provider\'s side, data transfer charged by the gigabyte when it leaves a cloud region (the register lists Azure\'s prices), and for many commercial APIs a charge per call or a monthly allowance. Retries multiply all of these, four times in the lab\'s outage without a budget. Page size changes the request count by the same factor (40,000 requests against 20,000 for the same data), and reading only changes can cut it by orders of magnitude. The larger cost is usually people\'s time: an export that was silently short is found weeks later, and every affected report must be re-run.</p>
<p><strong>Compliance.</strong> An API\'s terms of use are part of the interface: rate limits, permitted uses, and attribution. UK public-sector open data is usually published under the Open Government Licence, which requires an attribution statement; the Environment Agency\'s flood-monitoring API, for example, needs no registration but asks for one. Responses often carry personal data (RVW\'s readings carry account numbers), so log request IDs and counts, not bodies, and keep only what the purpose needs (the UK General Data Protection Regulation, UK GDPR, P03-T10). UK government guidance for APIs, in the register, asks providers to document rate limits and errors; when RVW publishes its own API (P02-T09), the same discipline applies in reverse.</p>
'''

S10 = '''<div class="project"><span class="tag">Project · 75 minutes · £0</span>
<h3 id="proj">rvw-tools: a reliable fetch command</h3>
<p class="pmeta">Needs: the two containers from <a href="#c-lab">Section 01</a>, with the mock running, and your <code>rvw-tools</code> from P02-T05 on a new branch. Add <code>httpx</code> to the project\'s dependencies and re-lock (pip freeze, or <code>uv add httpx</code>). Lab 2 later extends this command and adds its tests (P02-T07).</p>
<ol class="psteps">
<li>Copy <code>retrying.py</code> from <a href="#c-retry">Section 01</a> into <code>rvw_tools/retrying.py</code>. Read it line by line until you could explain each decision to a reviewer.</li>
<li>Write <code>rvw_tools/fetch.py</code> with a <code>main(argv)</code> that takes <code>--out</code> (a file name) and <code>--limit</code> (default 100) with <code>argparse</code>, reads <code>RVW_API</code> and <code>RVW_API_KEY</code> from the environment, and exits with 2, after logging which variable is missing, if either is absent.</li>
<li>Create one <code>httpx.Client</code> with the base URL, the key in its header, <code>httpx.Timeout(10, connect=3)</code>, and an event hook that adds an <code>X-Request-ID</code> to every request.</li>
<li>Write a generator that follows <code>next_cursor</code> until it is null, sending each request through <code>retrying.send</code> with one <code>RetryBudget</code> for the whole run, calling <code>raise_for_status()</code> on the result, and logging each page\'s number, size and request ID.</li>
<li>Write each reading as one JSON line (P02-T05) to <code>OUT.part</code>, and rename it to <code>OUT</code> only when every page has been read; on any <code>httpx.HTTPStatusError</code> or <code>httpx.TransportError</code>, delete the part file, log the error and exit with 1. Log the totals at the end: readings, requests, retries after failures, and waits the server asked for.</li>
<li>Switch on the faults below and run it. A correct solution behaves as shown: it rides out a 503 and twelve rate-limit waits, writes all 1,234 readings, refuses to write anything during an outage, and stops before calling the API when the key is missing.
''' + block('Faults on, three runs · real capture of the reference solution, 16 Dec 2026', 'shell',
            cap('c10_project.txt', marks={'attempt 1: 503 Service Unavailable; retrying in 0.04 s': 1, 'page 2: 100 readings': 2, 'page 13: 34 readings': 3,
                                        'wrote 1234 readings to readings.jsonl': 4, '1234 readings.jsonl': 5, 'giving up (4 attempt(s))': 6,
                                        "ls: cannot access 'later*'": 7, "missing environment variable 'RVW_API_KEY'": 8})) + \
    mtable([
        (1, 'A failure ridden out', 'The first request met the 503; one short wait and the retry succeeded'),
        (2, 'Paced by the server', 'From page 2 the rate limit answered 429, and each wait was the second the server asked for'),
        (3, 'The last page', '34 readings and a null cursor: 12 × 100 + 34 = 1,234'),
        (4, 'The totals', '26 requests: 13 pages, one retry after a failure and 12 waits the server scheduled, none of them counted against the budget'),
        (5, 'Proof', 'One line per reading, each a complete JSON object'),
        (6, 'An outage', 'Four attempts, then the client stopped'),
        (7, 'Nothing written', 'No partial file to be mistaken for a complete one; exit code 1'),
        (8, 'No key', 'Exit code 2 before any request was sent'),
    ]) + '''</li>
<li>Prove it: count the lines and the distinct <code>reading_id</code> values in your output (both 1,234); then switch on the <code>insert</code> fault and confirm a re-run still has no duplicates. Commit, push and open a pull request.</li>
</ol>
<div class="deliv"><b>Deliverable:</b> a pull request in <code>rvw-tools</code> adding <code>rvw_tools/retrying.py</code>, <code>rvw_tools/fetch.py</code> and the dependency, with the three runs\' output and your counts in the description.</div>
</div>
<p>The expected output comes from running a reference solution against the mock on 16 December 2026; the reference code is kept in the build record, not on this page. The request IDs and the short waits will differ in your run; the counts should not. To try the same habits on a real service, the Environment Agency\'s flood-monitoring API is open data with no registration and pages its lists with <code>_limit</code> and <code>_offset</code>; read its reference and its attribution terms first. This page\'s captures come from the mock only, so that they repeat.</p>
'''

S11 = scen('Logistics', 'The backfill that failed after an hour',
           'a parcel carrier replaced its tracking platform and ran a backfill: a script that read 14 months of delivery events from the old platform\'s API, page by page, with a bearer token from the carrier\'s identity service.',
           'the old platform was struggling under the load, because the script failed after about an hour with a stream of errors, each time at a different page.',
           'the script requested its token once, at the start. Tokens lasted 60 minutes. After that every call returned 401, and the script\'s retry loop treated 401 like a 503, retrying each page five times with backoff before moving on, so the run continued for hours recording failures, then reported partial success.',
           'about 2,900 pages read in the first hour, then 9,600 pages × 5 attempts of 401s; three runs before anyone read the status codes, and a weekend lost from the migration plan.',
           'a 401 is not a temporary failure: refresh the credential once and, if it fails again, stop. Long-running clients must obtain a new token before the old one expires, which OAuth libraries do when used properly (P06).') + \
    scen('Energy', 'The supplier API that halved the page size',
         'an energy retailer pulled half-hourly smart-meter consumption from a data provider\'s API each night, asking for pages of 1,000.',
         'a fault in the retailer\'s billing system, because about half of customers\' consumption went missing one night and bills were estimated.',
         'the provider had lowered its maximum page size to 500, documented in its release notes, and capped larger requests silently. The retailer\'s client treated any page shorter than it had asked for as the last one, so each night it read the first page of every query and stopped.',
         'about 48% of consumption records missing for 6 nights, some 210,000 estimated bills to correct, and a complaint-handling bill much larger than the provider\'s fees.',
         'the end of the data is whatever the API says it is (a null cursor, no next link, the total), never the size of a page. Subscribe to providers\' change notices, and reconcile record counts after every bulk read.') + \
    scen('Local government', 'The dashboard that was blocked for polling',
         'a council built a flood dashboard that polled a national open-data API for the latest level at each of 900 river gauges, one request per gauge, every 15 seconds.',
         'a fault at the provider, because one morning every request began to fail with 429 and then 403.',
         'the gauges reported every 15 minutes, so 59 of every 60 requests fetched data that had not changed. At 900 requests every 15 seconds, the dashboard sent about 5.2 million requests a day, far above the provider\'s fair-use limit, and its address was blocked.',
         '5.2 million requests a day against about 86,400 needed even at one request per gauge every 15 minutes, and none if the API\'s single "latest readings" request had been used instead.',
         'match the polling interval to how often the data changes, prefer one bulk request over hundreds of small ones where the API offers it, send conditional requests (P01-T12) so unchanged data costs little, and read the terms of use before going live.')

S12 = myth('HTTP libraries time out by default.',
           'requests and Python\'s <code>urllib</code> do not: without a <code>timeout</code> argument they can wait for ever, and so can any code built on them. httpx does, at 5 seconds for each kind of wait; code that moves between libraries changes behaviour without anyone editing a line of it.') + \
    myth('Exponential backoff is enough to prevent retry storms.',
         'Without jitter, clients that failed together retry together, at the same doubling intervals. Without a budget, every caller still multiplies its load during an outage. All three are needed.') + \
    myth('httpx follows redirects, as requests does.',
         'httpx returns the 3xx response unless <code>follow_redirects=True</code> is set, and <code>raise_for_status()</code> raises on it. Code moved from requests to httpx can stop working the day an API moves a path.') + \
    myth('An API key in an environment variable is secure.',
         'It is better than a key in the code, but every process run with that environment can read it, and it shows up in container settings (<code>docker inspect</code>), crash reports and debugging output. In production, keys belong in a secret store, or are replaced by a managed identity (P04-T07).') + \
    myth('With a vendor\'s client library (SDK), none of this applies.',
         'Software development kits wrap the same HTTP calls, each with its own defaults for timeouts, retries and paging, which differ between vendors and versions. Read them, set them, and check that the SDK\'s paging helper really reads every page.')
