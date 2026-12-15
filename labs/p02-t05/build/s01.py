from kit import *

S01 = []
A = S01.append

A('''<h3 id="c-lab">The lab used on this page</h3>
<p>Every capture comes from the <code>python:3.15-slim</code> image used in P02-T04, run as an ordinary user, with a virtual environment holding five pinned libraries: PyYAML and ruamel.yaml for YAML, lxml and defusedxml for XML, and jsonschema for JSON Schema. One capture also uses <code>node:26-slim</code>, to show how JavaScript reads the same JSON. The files are small and use RVW's meter-reading data model: an account number of 8 digits starting with 4, held as text; a meter serial such as <code>RV23104567</code>; the register in whole litres; and the time read, in UTC with a <code>Z</code>. P01-T02 covered how text becomes bytes (UTF-8, byte order marks, line endings); this page starts once the bytes have become text.</p>
''' + block('The lab environment · real capture, python:3.15-slim, 15 Dec 2026', 'shell',
            cap('c00_setup.txt', marks={'defusedxml==0.7.1': 1, 'jsonschema==4.26.0': 2, 'lxml==6.2.1': 3, 'PyYAML==6.0.5': 4, 'ruamel.yaml==0.19.1': 5})) + \
  mtable([
      (1, 'defusedxml', 'A wrapper that makes Python\'s XML parsers refuse dangerous constructs'),
      (2, 'jsonschema', 'Validates JSON data against a JSON Schema; it brought in four supporting packages of its own'),
      (3, 'lxml', 'A fast, full-featured XML library with XPath and XSD validation'),
      (4, 'PyYAML', 'The most widely used YAML library; it follows the older YAML 1.1 rules'),
      (5, 'ruamel.yaml', 'A YAML library that follows YAML 1.2 and can keep comments when rewriting files'),
  ]))

A('''<h3 id="c-four">Four formats, one record</h3>
<p>Systems exchange data as text in a handful of formats, and an architect will meet all four of these in the first month of any integration work. <dfn class="term">CSV</dfn> (comma-separated values) is a table: one record per line, fields separated by commas, no types. <dfn class="term">JSON</dfn> (JavaScript Object Notation) is a tree of objects, lists and a few value types; it is the default for web APIs. <dfn class="term">YAML</dfn> (originally "Yet Another Markup Language", now "YAML Ain't Markup Language") is a tree written with indentation, designed for people to read and edit; it is the usual format for configuration, including pipelines and Kubernetes, the container platform (P07). <dfn class="term">XML</dfn> (Extensible Markup Language) is a tree of named elements with attributes, older than JSON and still standard in finance, government and industrial systems.</p>
<p>The same RVW reading looks like this in each. The data is identical; what differs is what each format can say about it, and what a reader has to guess.</p>
<p>Two properties separate them and explain most of what follows. The first is <em>types</em>: how much the format itself says about whether a value is text, a number, a boolean or a date. CSV and XML say nothing, JSON says a little, and YAML guesses. Wherever the format is silent or guesses, the receiving program decides, and two programs can decide differently. The second is <em>structure</em>: CSV holds one flat table, while JSON, YAML and XML hold trees, so a reading with a list of corrections or a nested address fits the latter three naturally and CSV only awkwardly.</p>
''' + table(['Format', 'One reading', 'What the format itself knows'], [
    ['CSV', '<code>40012345,RV23104567,481345,2026-12-01T08:05:00Z</code>', 'Nothing but text and the order of the columns; the header row is a convention'],
    ['JSON', '<code>{"account_number": "40012345", "register_litres": 481345, …}</code>', 'Strings, numbers, true, false, null, lists and objects'],
    ['YAML', '<code>account_number: \'40012345\'</code> on one line, <code>register_litres: 481345</code> on the next', 'JSON\'s types and more, guessed from how the value looks unless quoted'],
    ['XML', '<code>&lt;reading account="40012345"&gt;&lt;litres&gt;481345&lt;/litres&gt;…</code>', 'Only text, in elements and attributes; types come from a schema'],
], cls='tw wide'))

A('''<h3 id="c-json">JSON: few types, and numbers without limits</h3>
<p>JSON has six kinds of value: an <em>object</em> (key-value pairs in braces, keys always strings), an <em>array</em> (an ordered list in brackets), a <em>string</em> in double quotes, a <em>number</em>, <code>true</code> or <code>false</code>, and <code>null</code>. That is all. There is no date type, no decimal type and no distinction between whole and fractional numbers, so every interface has to agree how those are written. Python's <code>json</code> module turns an object into a dict, an array into a list, and numbers into <code>int</code> or <code>float</code> depending on whether they contain a decimal point or exponent.</p>
''' + block('What JSON keeps and loses in Python · real capture, python:3.15-slim, 15 Dec 2026', 'shell',
            cap('c01_json.txt', marks={"'charge': 'float'": 1, "Decimal('27.74')": 2, 'm\\u00b3': 3, '{"flow": NaN}': 4, 'not JSON serializable': 5, '"read_at": "2026-12-01T08:05:00Z"': 6, "reads NaN   : {'flow': nan}": 7, 'Exceeds the limit (4300 digits)': 8})) + \
  mtable([
      (1, 'Types on arrival', 'The account number stays text because it was quoted; the charge arrives as a binary float, with the problems P02-T04 described'),
      (2, '<code>parse_float=Decimal</code>', 'Reads every fractional number as an exact Decimal instead. Better still, send money as a string or as integer pence, so no reader can turn it into a float'),
      (3, '<code>ensure_ascii</code>', 'By default Python writes characters outside ASCII (the basic 128-character set) as <code>\\u</code> escapes. Valid, but <code>ensure_ascii=False</code> writes readable UTF-8'),
      (4, 'NaN', 'Python writes <code>NaN</code> for "not a number" by default. NaN is not valid JSON, and strict parsers, including JavaScript\'s, reject the whole document'),
      (5, 'Dates', 'JSON has no date type, so the <code>json</code> module refuses a <code>datetime</code>'),
      (6, 'ISO 8601 text', 'The convention: write times as ISO 8601 strings in UTC with <code>Z</code>, as RVW\'s data model does, and parse them back explicitly'),
      (7, 'Reading NaN', 'Python\'s own <code>json.loads</code> accepts <code>NaN</code> too, so a test that writes and reads with Python alone will not catch it'),
      (8, 'A parser limit', 'Since Python 3.11, turning text of more than 4,300 digits into an <code>int</code> raises an error: a limit set to stop a huge number from tying up the processor'),
  ]) + '''
<p>The JSON standard, RFC 8259 (met in P01-T02), sets no limit on numbers, but warns that only numbers within the range of a 64-bit binary float (IEEE 754, P01-T02) are read the same everywhere, and names the safe range for whole numbers: up to 2<sup>53</sup> − 1 either side of zero. JavaScript stores every number as such a float, so above 2<sup>53</sup>, about 9 × 10<sup>15</sup>, it cannot hold every whole number. The same file, holding a billing partner\'s 64-bit reference number, read by Node.js and by Python:</p>
''' + block('One JSON number, two readers · real capture, node:26-slim and python:3.15-slim, 15 Dec 2026', 'shell',
            cap('c02_bigint.txt', marks={'{"partner_ref": 9007199254740993}': 1, 'v26.15.0 9007199254740992': 2, '9007199254740993': 3})) + \
  mtable([
      (1, 'The file', 'One identifier, one more than 2<sup>53</sup>'),
      (2, 'Node.js', 'Reads 9007199254740992, silently one less. The next number printed is <code>Number.MAX_SAFE_INTEGER</code>, 2<sup>53</sup> − 1: the largest whole number up to which every whole number can be held exactly. Above it some are skipped, so a value can silently become its neighbour; the last number, 9007199254740994, happens to be one JavaScript can hold, so it arrives intact'),
      (3, 'Python', 'Reads it exactly, because Python\'s <code>int</code> has no fixed size'),
  ]) + '''
<p>The rule that follows: <strong>identifiers are strings, not numbers</strong>, in JSON as everywhere else. An account number, a meter serial or a 64-bit database key is a label, and nobody does arithmetic on it. Sending it as a string means no reader can round it, drop its leading zeros or print it in scientific notation. RVW\'s own <code>reading_id</code> is a UUID sent as a string for exactly this reason. Recent JavaScript can recover the exact text of a number (Node.js 26 passes it to a <code>JSON.parse</code> reviver as <code>context.source</code>), but only if every client remembers to; a string needs nothing.</p>
<p>The <code>json</code> module has four main functions: <code>json.load</code> and <code>json.dump</code> read and write a file, and <code>json.loads</code> and <code>json.dumps</code> work on strings. They read a whole document into memory at once, which is fine for an API response and wrong for a 2 GB export. For large volumes, a common convention is <em>JSON Lines</em>: one complete JSON object per line, so a program can read and process one record at a time, and a file can be appended to or split without breaking its syntax. Hooks such as <code>object_hook</code> (called for every object as it is read) and <code>default</code> (called for every value <code>dumps</code> cannot write) let a program apply its type rules at the edge, for example turning ISO 8601 strings into aware <code>datetime</code> values in one place rather than throughout the code.</p>
''')

A('''<h3 id="c-yaml">YAML: readable, and too clever with plain values</h3>
<p>YAML expresses the same trees as JSON with less punctuation: indentation shows nesting, <code>key: value</code> lines make objects, and lines starting with <code>- </code> make lists. Indentation must use spaces, never tabs, and a wrong indent changes the meaning silently. Most JSON documents are also valid YAML. YAML's convenience is that unquoted values are given a type by how they look, and that is also its main trap. The current specification is YAML 1.2 (2009, revised as 1.2.2 in 2021), which narrowed the guessing; but PyYAML, the library most Python code uses, still follows YAML 1.1. The capture reads the same file with both; the second file shows anchors.</p>
''' + block('site.yaml', 'yaml', src('site.yaml')) + block('yaml_anchor.yaml', 'yaml', src('yaml_anchor.yaml')) + block('One YAML file, two versions of the rules · real capture, python:3.15-slim, 15 Dec 2026', 'shell',
            cap('c03_yaml.txt', marks={"country       False": 1, "standby_pump  False": 2, "firmware      3.1": 3, "file_mode     493": 4, "commissioned  datetime": 5,
                                     '"RV23104567": {': 6, 'safe_load  : ConstructorError': 7, 'unsafe_load: /work': 8})) + \
  mtable([
      (1, 'The "Norway problem"', 'YAML 1.1 reads <code>NO</code> as false, so Norway\'s country code becomes a boolean. <code>yes</code>, <code>no</code>, <code>on</code> and <code>off</code> (in lower, Title or UPPER case) are booleans too. YAML 1.2 keeps them as text'),
      (2, '<code>off</code>', 'A pump state written as a word becomes <code>False</code> under 1.1'),
      (3, '<code>3.10</code>', 'A version number is read as the float 3.1 under both rules: the trailing zero is lost. Quote it'),
      (4, 'Leading zero', 'YAML 1.1 reads <code>0755</code> as octal, so 493; YAML 1.2 reads it as 755. Neither keeps the text "0755"'),
      (5, 'Dates', 'Both libraries read an unquoted date as a <code>date</code> object, not a string (ruamel.yaml adds this beyond the YAML 1.2 core rules)'),
      (6, 'Anchors and merge', '<code>&amp;meter_defaults</code> names a block, <code>*meter_defaults</code> reuses it, and <code>&lt;&lt;:</code> (a YAML 1.1 merge key that most parsers still support) merges it in. The output shows each meter with the defaults filled in and its own values winning'),
      (7, '<code>safe_load</code>', 'Refuses a tag that would build an arbitrary Python object'),
      (8, '<code>unsafe_load</code>', 'Builds it, which here means running <code>os.getcwd()</code>. A malicious file could run any command instead'),
  ]) + '''
<p>Three habits avoid nearly all of this. Quote every value that should stay text: codes, versions, identifiers, anything with a leading zero. Load untrusted or shared YAML only with <code>yaml.safe_load</code> (or ruamel.yaml's <code>typ="safe"</code>), never <code>yaml.load</code> with an unsafe loader. Since PyYAML 6, <code>yaml.load</code> must be given a loader, so the loader named is what matters: <code>Loader=yaml.Loader</code> or <code>yaml.UnsafeLoader</code> builds objects, while <code>yaml.FullLoader</code> refuses this capture\'s tag. And, where a file is generated by a program, write it with a library that quotes for you, using the same YAML version as the reader (see Converting, below): the converter in the project writes <code>account_number: \'40012345\'</code> with quotes without being asked.</p>
<p>Two more YAML features are worth recognising. Block strings keep multi-line text readable: <code>|</code> keeps line breaks exactly, which suits scripts embedded in a pipeline file, and <code>&gt;</code> folds lines into one paragraph. A file can also hold several documents separated by <code>---</code>, which Kubernetes uses to keep related resources together and which <code>yaml.safe_load_all</code> reads one at a time. Comments start with <code>#</code>, one of YAML's advantages over JSON for configuration. An architect meets YAML mostly in GitHub Actions workflows, Azure Pipelines, Kubernetes manifests and application settings, so its traps tend to appear in deployments rather than in data: a pipeline setting that silently becomes <code>true</code> or <code>false</code> is the same failure as Norway.</p>
''')

A('''<h3 id="c-xml">XML: elements, attributes and namespaces</h3>
<p>An XML document is a tree of <dfn class="term">elements</dfn>, each with a start tag and an end tag (<code>&lt;litres&gt;481345&lt;/litres&gt;</code>), which can hold text, other elements and <dfn class="term">attributes</dfn>, name-value pairs inside the start tag (<code>account="40012345"</code>). There is exactly one root element. Everything is text; types come only from a schema. Whether a value is an attribute or an element is a design choice: attributes suit short, single values that describe the element; elements suit anything that might repeat, grow structure or need to be long.</p>
<p>A <dfn class="term">namespace</dfn> gives element names a unique owner, so that RVW's <code>reading</code> and someone else's <code>reading</code> cannot be confused. It is declared with <code>xmlns</code>, usually as a URI (a unique identifier in web-address form, which need not point anywhere). Every element inside then belongs to that namespace, and code that searches for the plain name finds nothing:</p>
''' + block('readings.xml', 'xml', src('readings.xml')) + block('The namespace miss, and the fix · real capture, python:3.15-slim, 15 Dec 2026', 'shell',
            cap('c04_xml.txt', marks={'{urn:rvw:readings:1}readings': 1, "findall('reading')    : []": 2, '2 elements': 3, "XPath smart litres": 4})) + \
  mtable([
      (1, 'The real name', 'Python shows the element\'s full name: the namespace in braces, then the local name'),
      (2, 'The miss', 'Searching for <code>reading</code> returns an empty list: no error, just no data'),
      (3, 'The fix', 'Map a short prefix to the namespace (<code>r</code>) and search for <code>r:reading</code>'),
      (4, 'XPath', 'A query language for XML trees. <code>//r:reading[@source=\'smart\']/r:litres/text()</code> means "the text of the litres element of every reading whose source attribute is smart"'),
  ]) + '''
<p><dfn class="term">XPath</dfn> paths read like file paths: <code>/</code> steps to a child, <code>//</code> searches at any depth, <code>@name</code> selects an attribute, and a condition in square brackets filters. Python's built-in <code>xml.etree.ElementTree</code> supports a small subset; lxml supports XPath 1.0 in full.</p>
<p>Two levels of correctness apply to XML. A document is <em>well-formed</em> if it follows XML's own rules: one root, every start tag closed, attributes quoted, special characters such as <code>&amp;</code> and <code>&lt;</code> escaped. Any XML parser rejects a document that is not. A document is <em>valid</em> if it also matches a schema that says which elements may appear where, covered below. The first line, <code>&lt;?xml version="1.0" encoding="UTF-8"?&gt;</code>, is the declaration; it can state the encoding, which the parser then uses to decode the bytes. XML is also the basis of older web service standards such as SOAP (an XML-based protocol for calling services), which an architect still meets in finance, government and enterprise systems such as SAP.</p>
''')

A('''<h3 id="c-xxe">XML external entities, and defusedxml</h3>
<p>XML documents can declare <em>entities</em>, named pieces of text that the parser substitutes when it meets <code>&amp;name;</code>. An <em>external</em> entity takes its text from a file or URL. If a service parses XML from outside with external entities enabled, an attacker can send a document whose entity points at a file on the server, and the parser will copy that file into the data: an <dfn class="term">XML external entity</dfn> (XXE) attack. The same feature can also make the server request internal URLs, and nested entities can expand a small document into gigabytes (the "billion laughs"). The document below declares such an entity; the capture gives it to four parsers.</p>
''' + block('xxe.xml', 'xml', src('xxe.xml')) + block('One malicious document, four parsers · real capture, python:3.15-slim, lxml 6.2.1, 15 Dec 2026', 'shell',
            cap('c05_xxe.txt', marks={'$ cat secret.txt': 1, "lxml, entities on :": 2, 'lxml, default     : XMLSyntaxError': 3, 'ElementTree       : ParseError': 4, 'defusedxml        : EntitiesForbidden': 5})) + \
  mtable([
      (1, 'The target', 'A file on the server that the document should never be able to read (the password is not real)'),
      (2, 'Entities on', 'A parser told to resolve entities copies the file into the <code>meter</code> element: the attack works'),
      (3, 'lxml default', 'lxml no longer loads external entities by default (since version 5.0 for its parser, and since 6.1.0, April 2026, for <code>iterparse</code>), so parsing fails instead'),
      (4, 'ElementTree', 'Python\'s built-in parser does not load them either, and fails'),
      (5, 'defusedxml', 'Rejects the document because it declares an entity at all, and says why: the safe, explicit choice for XML from outside'),
  ]) + '''
<p>Modern defaults in Python are safe against this particular attack, but older library versions, other languages\' parsers and code that switches features on "to make it work" are not; XXE is a regular finding in penetration tests (authorised, simulated attacks). The rule for any XML that crosses a trust boundary is to parse it with <code>defusedxml</code> (or the language\'s equivalent hardened settings) and to reject document type declarations (DTDs, the <code>&lt;!DOCTYPE …&gt;</code> section where entities are declared) altogether.</p>
<p>Entities are one case of a wider rule: a parser handling data from outside needs limits. Set a maximum document size before parsing, so that a 2 GB upload is refused rather than read into memory; limit nesting depth, since deeply nested JSON or XML can exhaust a parser; and set timeouts on any processing that a single message can trigger. Python\'s 4,300-digit limit on reading integers (c01) is one such limit, built in. Web frameworks and API gateways usually provide request size limits (P02-T09 and P01-T14); batch loaders need their own.</p>
''')

A('''<h3 id="c-csv">CSV: simple to write, easy to break</h3>
<p>CSV has a short description, RFC 4180, an informational document of the Internet Engineering Task Force (IETF) that records common practice rather than setting a standard, and most software follows it only loosely. The essential rules: records are separated by line breaks (CRLF, carriage return and line feed, in RFC 4180); fields by commas; a field containing a comma, a double quote or a line break should be wrapped in double quotes; and a double quote inside such a field is written twice. Two consequences surprise people. A record can span several lines of the file, so counting lines does not count records. And splitting a line on commas breaks any field that contains one. Python's <code>csv</code> module applies the rules properly, both reading and writing; <code>csv.writer</code> ends rows with CRLF, as RFC 4180 says, unless given <code>lineterminator="\\n"</code>, as this lab\'s CSV scripts are.</p>
<p>Reading CSV well in Python follows a pattern. Open the file with the agreed encoding and <code>newline=""</code>, as P02-T04 showed. Use <code>csv.DictReader</code>, which takes the column names from the header row, so that a reordered or extra column does not shift values; check the header against the expected names before reading any rows. Read row by row rather than loading the whole file, so a file of millions of rows needs little memory. When writing, <code>csv.writer</code> quotes only fields that need it by default; <code>quoting=csv.QUOTE_ALL</code> quotes everything, which some receiving systems prefer because it makes every field unambiguously text. If the dialect of an incoming file is unknown, <code>csv.Sniffer</code> can guess it from a sample, but a guess is no substitute for a written agreement.</p>
''' + block('Hand splitting against the csv module · real capture, python:3.15-slim, 15 Dec 2026 (fictional names; 01632 960 numbers are reserved for drama)', 'shell',
            cap('c06_csv.txt', marks={'"Flat 2, Mill Lane"': 1, 'lines in file      : 4': 2, "split(',') fields": 3, 'csv module rows    : 2': 4, 'as int             : 40012345': 5, '=1+1': 6})) + \
  mtable([
      (1, 'Quoted fields', 'The address contains a comma, so it is quoted; the note contains quotes and a line break'),
      (2, 'Lines are not records', 'Four lines of text, but a header and two records'),
      (3, 'Splitting by hand', 'The address is cut in two, so every later column shifts by one'),
      (4, 'The csv module', 'Two records, with the address and the multi-line note intact'),
      (5, 'An identifier as a number', 'The billing partner pads account numbers to 10 digits. Converted to an integer, the zeros are gone and the value no longer matches the partner\'s. Keep identifiers as text, and pad or strip deliberately'),
      (6, 'Writing', '<code>csv.writer</code> quotes only what needs quoting. It writes <code>=1+1</code> as it is, which matters below'),
  ]) + '''
<p>Delimiters vary. In countries that write decimals with a comma, spreadsheets often save CSV with semicolons, and tab-separated files are common; an interface specification must say which, as well as the encoding and line endings from P01-T02. Then there is Excel. Opening a CSV file in Excel converts values as it reads them: it removes leading zeros, shows numbers of 12 or more digits in scientific notation, keeps only 15 significant digits of longer numbers, and turns text that looks like a date into a date. Saved again, those conversions are written back into the file. Recent versions of Excel let a user switch these conversions off, but the defaults remain on (register). Finally, a field that begins with <code>=</code>, <code>+</code>, <code>-</code>, <code>@</code>, a tab or a carriage return can be treated by spreadsheets as a formula; a value supplied by a customer can therefore run a formula on the machine of whoever opens the export (<em>CSV injection</em>). Exports that people will open in spreadsheets should neutralise such fields: OWASP\'s CSV injection guidance gives the current method, and the common leading single quote does not survive a resave in Excel.</p>
''')

A('''<h3 id="c-schema">Schemas: JSON Schema and XSD</h3>
<p>A <dfn class="term">schema</dfn> is a machine-readable description of what a valid document looks like: which fields exist, which are required, their types, their allowed values and patterns. It turns an interface agreement into something a program can check on every message, and gives both sides one definition to point to. <dfn class="term">JSON Schema</dfn> describes JSON in JSON; its current published version is 2020-12, and work to publish it as an IETF standard is under way (register). <dfn class="term">XSD</dfn> (XML Schema Definition) describes XML in XML, and adds real types such as <code>xs:dateTime</code> and <code>xs:nonNegativeInteger</code>. CSV has no standard schema language in common use, which is one reason it suits only simple, well-agreed tables. The two schemas used in the capture, and later in the project:</p>
''' + block('reading.schema.json', 'json', src('reading.schema.json')) + block('readings.xsd', 'xml', src('readings.xsd')) + block('One bad JSON reading and one bad XML file, validated · real capture, python:3.15-slim, 15 Dec 2026', 'shell',
            cap('c07_schema.txt', marks={'40012345 is not of type': 1, "does not match '^RV": 2, '72000.5 is not of type': 3, "'guess' is not one of": 4, "XML   line 4": 5, "XML   line 10": 6})) + \
  mtable([
      (1, 'Type', 'The account number was sent as a number; the schema requires a string'),
      (2, 'Pattern', 'A regular expression, a pattern language for text (P02-T04\'s project used the same rule), rejects the lower-case serial'),
      (3, 'Integer', 'Litres must be a whole number'),
      (4, 'Enumeration', 'Only the four sources in the data model are allowed'),
      (5, 'XSD pattern', 'The XML schema rejects a serial one digit short, and says where'),
      (6, 'XSD type', '<code>xs:nonNegativeInteger</code> rejects 118200.5'),
  ]) + '''
<p>A schema checks shape, not meaning. It can say that <code>register_litres</code> is a whole number from 0 to 99,999,999; it cannot say that this reading is lower than the last one for the same meter, or that the account exists. Patterns check only what they say: <code>Z$</code> checks that <code>read_at</code> ends in Z, and would pass <code>"nonsenseZ"</code>. JSON Schema\'s <code>"format": "date-time"</code> describes a full timestamp, but in 2020-12 validators treat <code>format</code> as a note unless format checking is switched on. Those business rules stay in code, as in P02-T04's project, and an interface needs both. P03 returns to schemas as part of data modelling, and P09 to schemas as contracts between systems.</p>
<p>Schemas also have to change over time, and the way they change decides whether other systems break. Adding an optional field is usually safe for readers that ignore what they do not know; removing a field, renaming one, making an optional field required or narrowing an allowed value breaks existing senders or readers. JSON Schema's <code>"additionalProperties": false</code>, as in the capture, makes a schema strict: any unexpected field is an error. That catches mistakes early, but it also means every new field needs a new schema version before anyone can send it. Choosing strictness, and how versions are named and announced, is part of the interface agreement; P09 treats it in depth.</p>
''')

A('''<h3 id="c-convert">Converting between formats</h3>
<p>Converting is mostly a matter of deciding types explicitly at each step, because each format knows different things. From CSV, everything arrives as text, so the converter must say which columns become numbers and which stay text: <code>register_litres</code> becomes an <code>int</code>; <code>account_number</code> stays a string. Into JSON, write identifiers and timestamps as strings, and set <code>ensure_ascii</code> and <code>allow_nan</code> deliberately rather than relying on Python\'s defaults. Into YAML, use a library\'s safe writer, which quotes anything that would otherwise be read back as another type, as judged by that library\'s own YAML version. A YAML 1.2 writer such as ruamel.yaml leaves <code>NO</code> and <code>off</code> unquoted, and a 1.1 reader such as PyYAML then turns them into booleans, so agree which YAML version both sides use, or quote every string. Into XML, decide what becomes an attribute and what an element, put everything in the agreed namespace, and validate the result against the schema.</p>
<p>Some things do not survive a round trip and should not be expected to: comments in YAML and XML (most libraries drop them), the order of keys in some tools, YAML anchors (expanded into copies when converted to another format), the distinction between an XML attribute and an element, and anything CSV cannot express, such as nesting. The safest design is one internal representation, Python dicts and lists with known types, read from any format and written to any other, with tests that convert a file and back and compare. The project builds exactly that for RVW\'s readings.</p>
<figure class="diagram" id="dg-parse">
<svg viewBox="0 0 960 200" role="img" aria-labelledby="dgp-t dgp-d"><title id="dgp-t">From bytes to a trusted record</title><desc id="dgp-d">Five stages left to right: bytes are decoded to text, text is parsed by the format's rules into a tree, the tree is mapped to typed values, the typed values are checked against a schema, and the record is checked against business rules. Each stage can fail with its own kind of error.</desc>
<rect class="svg-box" x="10" y="40" width="170" height="80" rx="10"/><text class="svg-tb" x="24" y="70">Bytes → text</text><text class="svg-tm" x="24" y="94">encoding (P01-T02)</text>
<rect class="svg-box" x="200" y="40" width="170" height="80" rx="10"/><text class="svg-tb" x="214" y="70">Parse</text><text class="svg-tm" x="214" y="94">format's syntax rules</text>
<rect class="svg-acc" x="390" y="40" width="170" height="80" rx="10"/><text class="svg-tb" x="404" y="70">Map types</text><text class="svg-tm" x="404" y="94">identifiers as text</text>
<rect class="svg-box" x="580" y="40" width="170" height="80" rx="10"/><text class="svg-tb" x="594" y="70">Schema</text><text class="svg-tm" x="594" y="94">shape, types, patterns</text>
<rect class="svg-box" x="770" y="40" width="180" height="80" rx="10"/><text class="svg-tb" x="784" y="70">Business rules</text><text class="svg-tm" x="784" y="94">meaning (P02-T04)</text>
<path class="svg-line" d="M180 80 H200 M370 80 H390 M560 80 H580 M750 80 H770" stroke-width="2"/>
<text class="svg-tm" x="24" y="160">garbled text</text><text class="svg-tm" x="214" y="160">shifted columns</text><text class="svg-tm" x="404" y="160">lost zeros, NO → false</text><text class="svg-tm" x="594" y="160">wrong type</text><text class="svg-tm" x="784" y="160">lower reading</text>
</svg>
<figcaption>Each stage has its own typical failure, shown underneath. Most format traps live in the middle: the point where text is given a type.</figcaption>
</figure>
''')

A('''<h3 id="c-other">Other formats you will meet</h3>
<p>Four text formats cover most integration work, but an architect will meet others and should know where they fit. <strong>TOML</strong>, used by <code>pyproject.toml</code> (P02-T04), is a configuration format with explicit types and no indentation rules, designed to avoid YAML's guessing. <strong>JSON Lines</strong>, described above, carries large streams of JSON records. <strong>Parquet</strong> and <strong>Avro</strong> are binary formats for data platforms: Parquet stores a table column by column, compressed, so that analytics can read only the columns a query needs; Avro stores records with their schema and is common on event streams. Both carry types and a schema inside the file, which removes most of this page's traps, at the cost of not being readable by people; P03-T06 meets Parquet in analytics platforms, and P09-T13 meets Avro with schema registries. <strong>Protocol Buffers</strong> is a compact binary format defined by a schema file, used by gRPC (a framework for calling services between systems, P02-T08). And older systems still exchange <em>fixed-width</em> files, where each field occupies set character positions, which need the field positions written down as carefully as any CSV dialect.</p>
''')

A('''<h3 id="key-terms">Key terms</h3>
<dl class="defs">
<dt>Object and array</dt><dd>JSON\'s two containers: key-value pairs, and an ordered list.</dd>
<dt>Plain scalar</dt><dd>An unquoted YAML value, whose type is guessed from how it looks.</dd>
<dt>safe_load</dt><dd>PyYAML\'s loader that builds only plain data, never arbitrary objects.</dd>
<dt>Element and attribute</dt><dd>XML\'s named nodes, and the name-value pairs inside a start tag.</dd>
<dt>Namespace</dt><dd>A URI that owns a set of XML names, so that the same name from two owners cannot clash.</dd>
<dt>XPath</dt><dd>A path language for selecting parts of an XML tree.</dd>
<dt>XXE</dt><dd>An attack using external entities to make a parser read files or URLs.</dd>
<dt>Quoting (CSV)</dt><dd>Wrapping a field in double quotes so that commas, quotes and line breaks inside it are data.</dd>
<dt>Schema</dt><dd>A machine-checkable description of a valid document: JSON Schema or XSD.</dd>
</dl>
<h3 id="build-up">From bytes to a trusted record: the layers</h3>
<ol class="chain">
<li><span class="c-name">Bytes to text</span><span class="c-desc">Decoded with the agreed encoding (P01-T02).</span></li>
<li><span class="c-name">Syntax</span><span class="c-desc">Parsed by the format\'s rules: quoting, indentation, tags.</span></li>
<li><span class="c-name">Types</span><span class="c-desc">Values given their intended types: identifiers as text, money as Decimal, times as UTC.</span></li>
<li><span class="c-name">Schema</span><span class="c-desc">Shape, required fields, patterns and allowed values checked.</span></li>
<li><span class="c-name">Business rules</span><span class="c-desc">Meaning checked in code: the reading is not lower than the last.</span></li>
</ol>
<h3 id="compare">The four formats compared</h3>
''' + table(['', 'CSV', 'JSON', 'YAML', 'XML'], [
    ['Shape', 'One flat table', 'Tree', 'Tree', 'Tree with attributes'],
    ['Types', 'None: all text', 'String, number, boolean, null', 'Guessed from plain values unless quoted', 'None without a schema'],
    ['Schema', 'No common standard', 'JSON Schema', 'JSON Schema (as JSON data)', 'XSD'],
    ['50,000 readings (c09, uniform sample data)', '2.85 MB; 371 KB compressed', '8.60 MB; 425 KB', '6.75 MB; 421 KB', '8.10 MB; 427 KB'],
    ['Main traps', 'Quoting, delimiters, Excel', 'Large numbers, NaN, no dates', 'Plain-value guessing, unsafe loading', 'Namespaces, external entities'],
    ['Typical use', 'Bulk tabular exchange, exports', 'Web APIs, events', 'Configuration, pipelines', 'Finance, government, industrial standards'],
], cls='tw wide'))
