from kit import *

S01 = []
A = S01.append

A('''<h3 id="c-lab">The lab used on this page</h3>
<p>Every capture comes from two containers on one Docker network (P01-T04). The first, <code>rvw-mock</code>, runs a stand-in for RVW\'s readings API: 1,234 meter readings from 1 December 2026 that follow RVW\'s data model, served in pages, with switches that make it misbehave on request: answer slowly, fail with a chosen status code, hang, send its answer a little at a time, cut the last page short, or receive new readings while a client is paging. It is about 300 lines of standard-library Python, kept in the build record; this page treats it as a black box, as you would treat a supplier\'s API. The second container is the client: the <code>python:3.15-slim</code> image from P02-T04, run as an ordinary user, with a virtual environment holding one library, httpx, and its dependencies. The scripts read two environment variables: <code>RVW_API</code>, the base address, and <code>RVW_API_KEY</code>, a lab-only key. A small script, <code>fault.py</code>, switches the mock\'s faults on; it is lab control, not part of any client.</p>
<p>To run it yourself: create a network with <code>docker network create p02t06</code>; start the mock with <code>docker run -d --name rvw-mock --network p02t06 -e RVW_MOCK_KEY=… python:3.15-slim python /srv/rvw_mock.py</code> (with the mock\'s folder mounted at <code>/srv</code>); then start the client on the same network with <code>-e RVW_API=http://rvw-mock:8080</code> and the same key. Docker\'s network gives each container a name the other can resolve (P01-T11). The build machine also passed its web proxy and certificate bundle to pip when the virtual environment was created; that is a detail of the build environment, not something the lab needs.</p>
''' + block('The client environment · real capture, python:3.15-slim, 16 Dec 2026', 'shell',
            cap('c00_setup.txt', marks={'certifi==': 1, 'httpcore==1.0.9': 2, 'httpx==0.29.0': 3, "'readings': 1234": 4})) + \
  mtable([
      (1, 'certifi', 'A copy of the certificate authorities\' root certificates, used to check the server\'s certificate on HTTPS calls (HTTP protected by Transport Layer Security, TLS, P01-T13)'),
      (2, 'httpcore', 'httpx\'s lower layer: it manages connections and speaks HTTP/1.1 on them'),
      (3, 'httpx', 'The HTTP client library this page uses, at its current release'),
      (4, 'The mock answers', '<code>/health</code> needs no key and reports the 1,234 readings it holds'),
  ]))

A('''<h3 id="c-call">A first call: the client, the address and the credential</h3>
<p>An <dfn class="term">HTTP client library</dfn> builds the request P01-T12 described (method, path, headers, body), sends it over a connection, and turns the response into an object a program can inspect. Python has three in common use. <code>urllib.request</code> ships with Python but is awkward. <strong>requests</strong> has been the default for a decade; it is simple and very widely used. <strong>httpx</strong> offers almost the same interface as requests, adds HTTP/2 and asynchronous calls, and, importantly for this page, applies a timeout by default. Every lab on this phase uses httpx; where requests behaves differently this page says so, because you will read code written with both.</p>
''' + block('first_call.py', 'python', src('client/first_call.py', marks={'BASE = os.environ': 1, 'KEY = os.environ': 2, 'params={"limit": 2}': 3, 'r.links["next"]': 4})) + \
  mtable([
      (1, 'The address', 'Where the API lives is configuration: the same code runs against the mock, a test service and production'),
      (2, 'The credential', 'Read from the environment, so it is never in the file, the repository or a screenshot of the code. <code>os.environ[…]</code>, not <code>.get</code>: a missing key should stop the program at once'),
      (3, 'Query parameters', 'Passed as a dict; httpx encodes them into the URL (the web address) correctly, including characters that need escaping'),
      (4, 'Parsed Link header', 'httpx parses the <code>Link</code> header into <code>r.links</code>, keyed by relation'),
  ]) + block('The first call, a call with no credential, and a missing variable · real capture, 16 Dec 2026', 'shell',
            cap('c01_first.txt', marks={'GET http://rvw-mock:8080/v1/readings?limit=2': 1, '200 application/json request id': 2, '40012000 RV23012000': 3,
                                      'next_cursor: eyJ': 4, 'Link next  :': 5, "401 {'type'": 6, "KeyError: 'RVW_API_KEY'": 7})) + \
  mtable([
      (1, 'The request', 'The dict became <code>?limit=2</code>'),
      (2, 'The response', 'Status 200, JSON (JavaScript Object Notation, P02-T05), and a request ID (identifier) the server chose; <a href="#c-ids">Request IDs</a> below sends our own'),
      (3, 'The data', 'Two readings in RVW\'s format (P02-T05): account numbers and serials as strings, litres as whole numbers, times in Coordinated Universal Time (UTC)'),
      (4, 'A cursor', 'An opaque token marking where the next page starts. It looks like Base64 (P01-T02); the client must not decode or build it'),
      (5, 'The same, as a link', 'The server also sends the full next URL in a <code>Link</code> header (RFC 8288, one of the Internet\'s Request for Comments standards), so a client can follow it without knowing the parameter names'),
      (6, 'No credential', '401 with a problem-details body (RFC 9457, met in P01-T12): <code>type</code>, <code>title</code>, <code>status</code> and <code>detail</code>'),
      (7, 'Fail fast', 'With the variable missing, the program stops on its first line, before it sends anything, rather than calling the API with an empty key'),
  ]) + '''
<p>APIs take credentials in two common shapes. An <dfn class="term">API key</dfn> is a long random string issued to a client, usually sent in a header of the provider\'s choosing (<code>X-API-Key</code> here); it identifies the caller and is valid until revoked. A <dfn class="term">bearer token</dfn> is sent as <code>Authorization: Bearer &lt;token&gt;</code>; whoever bears it is treated as its owner, so it is usually short-lived and obtained from an identity service. The mock accepts either. In code the rules are the same for both: read the secret from the environment or a secret store (P04-T11), put it in a header, never in the URL, and never write it to a log. Keys in URLs end up in proxy logs, browser history and error messages; the request-ID capture at the end of this section shows httpx logging every full URL it calls. How tokens are obtained and refreshed with OAuth 2.0, the standard protocol for granting access, belongs to P06; on this page a token is simply a value the program has been given.</p>
<p>Two more headers are worth sending on every call. A <code>User-Agent</code> that names the client and its version, such as <code>rvw-tools/0.3</code>, lets a provider see which program is misbehaving and contact its owner rather than block an address; many public APIs ask for one in their terms. And <code>Accept: application/json</code> says what the client can read. Going the other way, <code>json=</code> sends a Python dict as a JSON body with the right <code>Content-Type</code>, and <code>r.json()</code> parses the response. <code>r.json()</code> raises an error if the body is not JSON at all, which is what happens when a gateway in front of the API answers with its own web page (HTML) describing the error (P01-T12): one more reason to check the status before reading the body.</p>
''')

A('''<h3 id="c-reuse">Sessions: one client, many calls</h3>
<p>Each call to <code>httpx.get</code> builds a new client, opens a new connection, sends one request and closes everything. P01-T08 showed what that costs on the network: a TCP (Transmission Control Protocol) handshake for every call, and a TLS handshake too over HTTPS, each at least one round trip. A program that makes more than one call should create one <code>httpx.Client</code> (in requests, a <code>Session</code>) and reuse it: the client keeps a <dfn class="term">connection pool</dfn>, so later calls reuse an open connection, and it holds the settings every call shares, such as the base URL, headers and timeouts.</p>
''' + block('reuse.py', 'python', src('client/reuse.py')) + \
  block('Twenty calls each way, counted by the mock · real capture, 16 Dec 2026', 'shell',
        cap('c02_reuse.txt', marks={'httpx.get x 20': 1, 'Client.get x 20': 2})) + \
  mtable([
      (1, 'No reuse', 'Twenty connections, one per call'),
      (2, 'One client', 'One connection for all twenty, and about a third of the time, even here, where the two containers share a machine and the handshake costs almost nothing. Across a region boundary, or over HTTPS, the difference grows with every round trip saved (P01-T08)'),
  ]) + '''
<p>A client should be closed when the program has finished with it, which the <code>with</code> block does. httpx\'s pool keeps up to 20 idle connections for 5 seconds by default; P01-T08\'s failure card on pooled connections that fail after a quiet spell explains why idle times must stay shorter than every timeout on the path.</p>
<p>httpx also offers <code>httpx.AsyncClient</code>, the same interface for Python's asynchronous code, where one program can have hundreds of calls in flight at once. Concurrency is powerful and easy to misuse: fifty calls in parallel are fifty times the request rate, so a concurrent client needs a limit on calls in flight (the pool's <code>max_connections</code>, or a semaphore, a counter that lets only so many tasks proceed at once) set from the provider's rate limit, not from how fast the client can go. For most jobs that read pages one after another, a plain <code>Client</code> is simpler and fast enough; cursor paging is sequential anyway, because each page's cursor comes from the one before.</p>
''')

A('''<h3 id="c-timeouts">Timeouts: four waits, not one</h3>
<p>A call can wait in four places, and httpx sets a limit on each: <dfn class="term">connect</dfn> (establishing the connection), <dfn class="term">write</dfn> (sending the request), <dfn class="term">read</dfn> (each wait for more of the response) and <dfn class="term">pool</dfn> (waiting for a free connection from the client\'s pool). httpx sets all four to 5 seconds unless told otherwise. requests and <code>urllib</code> set none: their documentation warns that without a timeout a call can wait for ever. Most code that hangs in production was written with one of those two and no <code>timeout=</code> argument. P01-T09 showed what each wait looks like on the network (a refused connection fails at once; a dropped one waits); this page sets the limits in code. Each case runs against the mock with a fault switched on:</p>
''' + block('timeouts.py', 'python', src('client/timeouts.py')) + \
  block('A hung server, with and without a timeout, and a port that never accepts · real capture, 16 Dec 2026', 'shell',
        cap('c03_timeouts.txt', marks={'ReadTimeout: timed out': 1, 'exit code 124': 2, 'ConnectTimeout: timed out': 3})) + \
  mtable([
      (1, 'Default read timeout', 'The mock accepted the request and never answered. httpx gave up after its default 5 seconds with <code>ReadTimeout</code>'),
      (2, 'No timeout', 'With <code>timeout=None</code>, the behaviour requests and <code>urllib</code> have by default, the program waited until the shell\'s <code>timeout 20</code> killed it (exit code 124). Without that, it would have waited as long as the server held the connection: here an hour'),
      (3, 'Connect timeout', 'Port 8081 on the mock never accepts connections, because its queue is full, so the attempt is ignored rather than refused. The 3-second connect limit decided, not the 10 seconds allowed for the rest'),
  ]) + '''
<p>A connect timeout can be short, because a healthy server accepts within a round trip or two; a few seconds covers anything but an intercontinental path. A read timeout must be longer than the slowest response the API legitimately gives, which comes from its documentation or measurement (P01-T15), not from a guess.</p>
''')

A('''<h3 id="c-deadline">A read timeout is not a deadline</h3>
<p>The read timeout limits each wait for data, not the whole response. A server that sends a little every few seconds, because it is overloaded, because a proxy is buffering, or because the response is enormous, never trips it. The mock\'s <code>trickle</code> fault sends a 2,330-byte page 100 bytes a second:</p>
''' + block('A slow answer against a read timeout, then against a total deadline · real capture, 16 Dec 2026', 'shell',
            cap('c04_trickle.txt', marks={'status 200 2330 bytes': 1, 'elapsed 23.1 s': 2, 'TimeoutError: no complete response within 8 s': 3})) + \
  mtable([
      (1, 'It succeeds', 'Every wait between chunks was about a second, well inside the 5-second read timeout, so the call completed'),
      (2, 'After 23 seconds', 'Nearly five times the timeout the code appears to set. A caller with its own 10-second limit would long since have given up'),
      (3, 'A total deadline', '<code>get_with_deadline</code> streams the body and checks the clock between chunks, so the whole call is bounded: here at 8 seconds'),
  ]) + '''
<p>httpx has no single setting for the time a whole call may take, and neither does requests. When a call sits inside something with its own time limit, such as a web request, a gateway or a scheduled job\'s window, the client needs a <dfn class="term">deadline</dfn>: a total time after which it stops, whatever stage it has reached. Streaming with a clock check, as here, is one way; running the call in a task that is cancelled after the deadline, as asynchronous code can, is another. The deadline is the client\'s side of the timeout chain P01-T12 described: each hop must give up before the one in front of it.</p>
''')

A('''<h3 id="c-retry">Retries: what, how often, and how far apart</h3>
<p>P01-T12 set the retry contract by status: never retry a 4xx error other than 429 (the same request will fail the same way); retry 429, and 503 when it carries <code>Retry-After</code>, after the time the server gives; retry 502, 503, 504 and a lost connection only if the request is idempotent, meaning safe to repeat. In code that becomes four decisions: which outcomes to retry, how many attempts, how long to wait between them, and when to stop retrying altogether. The module below is the one this page and the project use:</p>
''' + block('retrying.py', 'python', src('client/retrying.py', marks={'RETRY_STATUS = {429, 502, 503, 504}': 1, 'class RetryBudget': 2, 'def backoff': 3, 'def retry_after': 4,
                                                                   'attempts = 1': 5, 'except httpx.TransportError': 6, 'scheduled = wait is not None': 7})) + \
  mtable([
      (1, 'What to retry', 'Only outcomes that can change: rate limiting, a gateway that could not reach the server, a server briefly unavailable or too slow'),
      (2, 'Retry budget', 'Caps retries for the whole run at 10% of requests (plus three), so a client stops adding load when the service is down; <a href="#c-budget">Budgets</a> below shows why'),
      (3, 'Exponential backoff with full jitter', 'The ceiling doubles each time (0.5, 1, 2, 4 seconds, never above 8) and the wait is a random point below it'),
      (4, '<code>Retry-After</code>', 'Either a number of seconds or an HTTP date (RFC 9110); when the server says when, the client waits that long'),
      (5, 'Safety', 'A POST is sent once unless it carries an <code>Idempotency-Key</code>, because repeating it could do the work twice (P01-T12)'),
      (6, 'Transport failures', 'Timeouts, refused and reset connections and bodies cut short are all <code>httpx.TransportError</code>; httpx itself retries only failed connection attempts, and only when told to'),
      (7, 'Scheduled waits', 'A wait the server asked for is not a guess, so it does not spend the budget; <a href="#c-rate">Rate limits</a> below shows why that matters'),
  ]) + '''
<p><dfn class="term">Exponential backoff</dfn> spaces attempts further apart each time, so a struggling server gets more room the longer it struggles. <dfn class="term">Jitter</dfn> adds randomness, so that a thousand clients that failed at the same moment do not all retry at the same moment, which would recreate the spike that failed them. "Full jitter" picks the wait uniformly between zero and the ceiling; it spreads load most evenly, at the cost of some waits being very short. The capture seeds the random generator only so that it repeats exactly.</p>
''' + block('Two failures then success, a rate limit, an outage, a bad request and a retried POST · real capture, 16 Dec 2026', 'shell',
            cap('c05_retry.txt', marks={'retrying in 0.50 s': 1, 'retrying in 3.00 s': 2, 'giving up (4 attempt(s))': 3, "result: 503 0 readings": 4,
                                      "result: 422": 5, 'result: 200 replayed: true': 6})) + \
  mtable([
      (1, 'Backoff with jitter', 'Two 503s, waits of 0.06 and 0.50 seconds (below ceilings of 0.5 and 1), then success: the caller never knew'),
      (2, 'Told when', 'A 429 with <code>Retry-After: 3</code>: the client waited exactly 3 seconds, not its own guess'),
      (3, 'Bounded', 'Ten failures queued and four attempts allowed: the client stopped after 1.7 seconds of waiting'),
      (4, 'Then what?', '<code>send</code> returns the last response; the caller must still check it. This demonstration does not, and reports zero readings: the bug in <a href="#c-errors">Errors</a> below'),
      (5, 'Not retried', 'A 422 names the bad parameter. Retrying would fail identically, so the answer came back at once'),
      (6, 'A safe retry of a POST', 'The mock stored the reading and then answered 503. The client retried with the same idempotency key, and the API returned the reading it had already created with 200 and <code>Idempotent-Replayed: true</code>. A key generated afresh inside the retry loop would have defeated this'),
  ]))

A('''<h3 id="c-budget">Retry budgets: limiting the damage of an outage</h3>
<p>Retries are kind to a service that has a brief failure and cruel to one that is down. Each caller that retries four times sends four times its normal load just when the service can handle least, and P01-T09 showed how retries in several layers multiply. A <dfn class="term">retry budget</dfn> limits retries for a whole client, not per call: here, retries may be at most 10% of the requests made so far, plus three, so the first few failures are retried and a sustained outage is not. The capture makes 30 calls while the mock answers every request with 503:</p>
''' + block('Thirty calls during an outage, without and with a budget · real capture, 16 Dec 2026', 'shell',
            cap('c06_budget.txt', marks={'no budget : 120 requests': 1, '10% budget:  37 requests': 2})) + \
  mtable([
      (1, 'No budget', 'Every call tried four times: 120 requests, and nearly a minute spent waiting, for the same 30 failures'),
      (2, 'A 10% budget', 'Seven retries, then each call failed at once: 37 requests, 2.4 seconds, the same result, and less than a third of the load on a service trying to recover'),
  ]) + '''
<p>Failing fast is the point: the job reports the outage in seconds, and the service is not buried as it comes back. Resilience libraries add a <em>circuit breaker</em>, which stops calling a failing service altogether for a while; P08 covers it with the other resilience patterns.</p>
''')

A('''<h3 id="c-pages">Pagination: getting every page</h3>
<p>An API that can return thousands of records returns them a page at a time. Four styles are common. <strong>Offset and limit</strong> (<code>?offset=100&amp;limit=50</code>) asks for "50 records, skipping 100". <strong>Page number</strong> (<code>?page=3&amp;per_page=50</code>) is the same idea counted in pages. A <strong>cursor</strong> (<code>?cursor=…</code>) is an opaque token from the previous page that marks exactly where the next page starts. And a <strong><code>Link</code> header</strong> carries the next page\'s full URL, whatever style lies behind it; GitHub\'s API works this way. RVW\'s readings API uses cursors, as its data model says, and the mock also offers offset paging, newest first, so the two can be compared.</p>
''' + block('pages.py', 'python', src('client/pages.py')) + \
  block('The first page, every page, and paging while new readings arrive · real capture, 16 Dec 2026', 'shell',
        cap('c07_pages.txt', marks={'first : 50 readings': 1, 'cursor: 25 requests': 2, 'link  : 13 requests': 3, '1369 received, 1234 distinct, 135 duplicates': 4,
                                  'missed by this read: 140 readings': 5, '1369 received, 1369 distinct, 0 duplicates': 6, 'missed by this read: 5 readings': 7})) + \
  mtable([
      (1, 'The first-page bug', 'One request, 50 readings, no error. The response said there was more; the code never asked'),
      (2, 'Following cursors', 'All 1,234, in 25 requests of 50'),
      (3, 'Following links', 'All 1,234 in 13 requests: the code asked for pages of 100, and the link kept that size'),
      (4, 'Offset while data changes', 'Five new readings arrived after each page. Newest first, each arrival pushed every record down five places, so each page began with five already seen: 135 duplicates'),
      (5, 'And misses', 'The 140 readings that arrived during the read sat in front of the offset, where the client never looked again'),
      (6, 'Cursor while data changes', 'The same arrivals: no duplicates, because the cursor marks a position in a stable order, not a count'),
      (7, 'Only the last arrivals', 'The five that arrived after the final page: those belong to the next run'),
  ]) + '''
<p>Three rules follow. Loop until the API says there are no more pages: a null cursor, no <code>next</code> link, or an offset past the total. Never decide the end from a page being shorter than you asked for, because servers may cap the page size below your request. And when data changes while you read, prefer cursors; with offset paging, read oldest first and de-duplicate by ID, or read from a fixed point in time if the API offers one. Cursors have limits of their own: they cannot jump to page 40, and some expire after minutes, so a long read must not pause between pages.</p>
''')

A('''<h3 id="c-errors">Errors: checking the status, reading the problem</h3>
<p>httpx, like requests, does not raise an exception for a 4xx or 5xx response: a response arrived, so as far as the library is concerned the call succeeded. The program must check. <code>r.raise_for_status()</code> raises <code>httpx.HTTPStatusError</code> for any 4xx or 5xx, and also for a 3xx, because httpx does not follow redirects unless <code>follow_redirects=True</code> is set (requests follows them by default). Failures below HTTP (timeouts, refused or reset connections, a body cut short) raise <code>httpx.TransportError</code> subclasses. The two together are <code>httpx.HTTPError</code>.</p>
''' + block('errors.py', 'python', src('client/errors.py')) + \
  block('A 503 without and with a status check, and a last page cut short · real capture, 16 Dec 2026', 'shell',
        cap('c08_errors.txt', marks={'exported 0 readings': 1, '503 Service unavailable: Injected fault': 2, 'RemoteProtocolError': 3})) + \
  mtable([
      (1, 'Silent', 'The 503\'s problem body has no <code>items</code>, <code>.get</code> supplied an empty list, and the program exported nothing and exited 0. A scheduler would record success'),
      (2, 'Checked', 'The same 503 became an exception with the problem\'s title and detail, the server\'s request ID, and exit code 1'),
      (3, 'Cut short', 'The mock sent half of the last page and closed the connection. The <code>Content-Length</code> header said 6,497 bytes, so httpx knew and refused to hand over a partial body'),
  ]) + '''
<p>Good error handling turns each failure into one clear outcome: the status, the problem\'s <code>title</code> and <code>detail</code> (and the <code>errors</code> list on a 422), the request ID for the provider\'s support team, and a non-zero exit code or a raised exception, never a quiet empty result.</p>
''')

A('''<h3 id="c-rate">Rate limits, seen from the client</h3>
<p>Most APIs limit how many requests a client may make in a period, and answer 429 Too Many Requests beyond it, usually with <code>Retry-After</code>. Many also report the allowance as it is used, in headers whose names vary by provider (<code>X-RateLimit-Remaining</code> is common); a draft from the Internet Engineering Task Force (IETF) standardising them as <code>RateLimit</code> and <code>RateLimit-Policy</code> reached version 12 in November 2026 and is not yet a standard. From the client\'s side, a 429 is not a failure: the server is healthy and is telling the client how fast to go. The first version of this page\'s retry module counted those waits against the retry budget like any other retry. Run against a limit of one request a second, the project\'s fetch gave up part-way through a perfectly healthy API:</p>
''' + block('The first version of retrying.py, on a bulk read against a rate limit · real capture, 16 Dec 2026', 'shell',
            cap('c11_budget429.txt', marks={'"capacity": 2': 1, 'page 7: 100 readings': 2, 'giving up (budget spent): 429': 3, "ls: cannot access": 4})) + \
  mtable([
      (1, 'The limit', 'Bursts of two, then one request a second'),
      (2, 'Progress', 'Seven pages had been read, the last after a one-second wait the server asked for (<code>tail</code> shows only the last five lines)'),
      (3, 'Wrongly abandoned', 'Those waits had used up a budget meant for outages'),
      (4, 'Nothing written', 'At least the fetch wrote nothing rather than a partial file (the project builds it that way)'),
  ]) + '''
<p>The fix, now in <code>retrying.py</code> (marker 7), is to treat a wait the server scheduled differently from a retry the client guessed. Better still, a bulk client can pace itself to the published limit, sending one request a second when that is the allowance, so that it rarely meets a 429 at all.</p>
<p>Pacing is a few lines: record when the last request was sent and, before the next, sleep for whatever remains of the interval the limit implies (a tenth of a second at 10 requests a second). Where several processes share one key, they share one allowance too, so either they agree a split or a single process does the calling. A provider's limit can also differ by endpoint, by time of day or by plan, so the client should read it from the documentation or the response headers, not hard-code a number someone remembered.</p>
''')

A('''<h3 id="c-ids">Request IDs: finding the same call on both sides</h3>
<p>When a call fails, the provider\'s first question is "which request?". A <dfn class="term">request ID</dfn> answers it (P01-T15). If the client generates one, sends it as <code>X-Request-ID</code> and logs it, the same ID appears in both sides\' logs. httpx\'s <dfn class="term">event hooks</dfn> run a function on every request or response a client handles, which keeps this out of the calling code:</p>
''' + block('ids.py', 'python', src('client/ids.py')) + \
  block('The client\'s log, then the mock\'s, for the same two calls · real capture, 16 Dec 2026', 'shell',
        cap('c09_ids.txt', marks={'INFO    httpx HTTP Request: GET http://rvw-mock:8080/v1/readings?limit=1': 1, 'rvw.client GET /v1/readings -> 200 rid=': 2, 'GET /v1/readings?limit=1 200': 3})) + \
  mtable([
      (1, 'httpx\'s own log', 'At INFO level httpx logs every request with its full URL. Anything in the query string, such as a key, would be in the log too'),
      (2, 'The client\'s line', 'Method, path, status and the ID it sent'),
      (3, 'The server\'s line', 'The same ID, so a support team can find this exact call among millions'),
  ]) + '''
<p>What a client should log for each call is short: method, path, status, duration, attempt number and request ID, plus the counts at the end of a run. What it should not log is as important: credentials, full request or response bodies (which may hold personal data), and full URLs if anything sensitive could be in a query string. Logs are kept longer and read by more people than the data itself. A request ID also lets a client join its own log lines together when one logical call made several attempts; P07 extends the same idea to traces that follow a call across services.</p>
''')

A('''<h3 id="key-terms">Key terms</h3>
<dl class="defs">
<dt>Client (session)</dt><dd>An object holding shared settings and a connection pool, reused for many calls.</dd>
<dt>API key and bearer token</dt><dd>Credentials sent in a header: a long-lived issued key, and a usually short-lived token that grants access to whoever holds it.</dd>
<dt>Connect, read, write, pool timeouts</dt><dd>Limits on each kind of wait within one call.</dd>
<dt>Deadline</dt><dd>A limit on the total time a call, with its retries, may take.</dd>
<dt>Exponential backoff with jitter</dt><dd>Waits that double between attempts, each a random point below the ceiling.</dd>
<dt>Retry budget</dt><dd>A cap on retries across a whole client, so outages are not amplified.</dd>
<dt>Cursor</dt><dd>An opaque token from one page that marks where the next begins.</dd>
<dt>Problem details</dt><dd>The standard JSON error body: type, title, status, detail (RFC 9457).</dd>
<dt>Request ID</dt><dd>An identifier sent and logged by both sides for one request.</dd>
</dl>
<h3 id="build-up">One reliable call: the layers</h3>
<ol class="chain">
<li><span class="c-name">Configuration</span><span class="c-desc">Address and credential from the environment; one client, reused.</span></li>
<li><span class="c-name">Limits</span><span class="c-desc">Connect and read timeouts on every call, and a deadline over the whole.</span></li>
<li><span class="c-name">Retries</span><span class="c-desc">Only what can succeed later, only when safe, with backoff, jitter and a budget.</span></li>
<li><span class="c-name">Every page</span><span class="c-desc">Loop until the API says there is no more; cursors when data changes.</span></li>
<li><span class="c-name">Every outcome</span><span class="c-desc">Status checked, problem details reported, request ID logged, a non-zero exit on failure.</span></li>
</ol>
<h3 id="compare">Pagination styles compared</h3>
''' + table(['', 'Offset and limit', 'Page number', 'Cursor', 'Link header'], [
    ['Request', '<code>?offset=100&amp;limit=50</code>', '<code>?page=3&amp;per_page=50</code>', '<code>?cursor=…&amp;limit=50</code>', 'Follow the URL given'],
    ['End of data', 'Offset passes the total', 'Empty page, or page passes the count', 'Next cursor is null', 'No <code>next</code> link'],
    ['Jump to any page', 'Yes', 'Yes', 'No', 'Only to links offered'],
    ['When data changes during the read', 'Duplicates and misses (c07)', 'The same as offset', 'Stable', 'Depends on what lies behind it'],
    ['Cost to the server deep in the data', 'Grows with the offset', 'Grows with the page', 'Constant', 'As behind it'],
    ['Typical use', 'Small, static lists; admin screens', 'User-facing lists', 'Feeds, exports, large tables', 'Public APIs such as GitHub\'s'],
], cls='tw wide'))
