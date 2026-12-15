from kit import *

S02 = '''<p>Most integration failures are not network failures; they are disagreements about data. One system writes a value, another reads it, and the two have different ideas of what it means: a number or a label, a date or a string, a boolean or a country. Each format has places where that disagreement hides, and an architect who knows them can prevent most of these failures with a few lines in an interface specification: identifiers as strings, times as UTC ISO 8601 text, money as text or integer minor units, a schema, and a sample file that includes the awkward cases.</p>
<p>Formats are also security boundaries. A parser is the first code to touch data from outside, and XML entities, unsafe YAML loaders and spreadsheet formulas have all been used to run code or read files on systems that only meant to read data. And formats carry cost: the same 50,000 readings are three times larger as JSON as they are as CSV, although compression closes most of the gap. Choosing a format is a design decision with consequences for reliability, security and cost, not a matter of taste.</p>
'''

S03 = '''<ol>
<li><strong>Which values are identifiers, and how are they written?</strong> Anything that is a label should be a string, everywhere.</li>
<li><strong>How are dates, times, money and missing values represented?</strong> Each needs an explicit rule, because none of the formats settles it.</li>
<li><strong>Is there a schema, and does the sending side validate against it too?</strong> One definition, checked at both ends.</li>
<li><strong>Which parser and which settings read data from outside?</strong> Safe loaders and hardened XML parsing at every trust boundary.</li>
<li><strong>Will a person ever open this file in a spreadsheet?</strong> If so, its identifiers and formulas need protecting.</li>
</ol>
<p>The beginner's mistake is to look at a sample file, see that it parses, and move on. Experienced architects ask what the awkward record looks like (the comma in the address, the leading zero, the very large identifier, the missing value) and make sure the specification, the schema and the test data all include it.</p>
<div class="callout frame" id="expert-frame"><div class="clabel">Expert frame</div>
<p>A data format is a shipping container's manifest. The goods are the same whatever the manifest says, but a manifest that writes "NO" for Norway, records the crate number as a quantity, or lists a pallet in a language the receiver cannot read sends the goods to the wrong place. The schema is the customs form that every manifest must match; the business rules are the inspector who checks that the goods make sense.</p>
<p class="limit"><b>Where the analogy breaks:</b> a manifest is only read; a data file is parsed by code. A hostile manifest cannot open the warehouse door, but a hostile XML or YAML file can, if the parser is allowed to act on it.</p>
</div>
'''

S04 = '''<h3 id="ex-spec">Specifying a file for a partner</h3>
<p>RVW is agreeing a daily readings file with its billing partner. The partner suggests "a CSV with the usual columns". The architect turns that into decisions, each one closing a trap from Section 01:</p>
''' + table(['Decision', 'Agreed value', 'Trap it closes'], [
    ['Format and dialect', 'CSV with RFC 4180\'s quoting rules (comma delimiter, double-quote quoting, header row with fixed names), but with LF line endings', 'Semicolons from regional settings; columns matched by position'],
    ['Encoding and line endings', 'UTF-8 without a byte order mark (BOM), and LF (line feed) line endings (P01-T02)', 'Garbled names; a first column name that no longer matches'],
    ['Identifiers', '<code>account_number</code> as 8 digits, no padding; the partner pads to 10 on its side', 'Lost or extra zeros between two systems'],
    ['Numbers', '<code>register_litres</code> as a whole number of litres, digits only, no separators', 'Floats, thousands separators, scientific notation'],
    ['Times', 'ISO 8601 in UTC with <code>Z</code>: <code>2026-12-01T08:05:00Z</code>', 'Local times, ambiguous 01/02 dates, clock changes'],
    ['Missing values', 'An empty field means unknown; no "N/A", "null" or 0', 'Zero readings that were really missing'],
    ['Validation', 'A published JSON Schema for each record as converted; both sides validate; the file is rejected whole if any row fails', 'A partly loaded file that nobody notices'],
    ['Handling', 'Never opened and resaved in a spreadsheet; a sample file with the awkward cases is part of the agreement', 'Excel\'s conversions; a specification nobody tested'],
], cls='tw wide') + '''
<p>Eight lines of agreement replace weeks of later reconciliation. The sample file matters as much as the text: it should contain an address with a comma, a note with a line break, the largest and smallest valid readings, and an empty optional field, so that both sides\' parsers are tested against the cases that break them.</p>

<h3 id="ex-diagnose">Diagnosing a broken partner feed</h3>
<p>The partner also sends RVW a daily file of its own, carrying account numbers in its 10-digit padded form. After a change on the partner's side, 4% of RVW's accounts stop matching in the nightly reconciliation. The architect works from the data outward:</p>
<ol>
<li><strong>Look at the raw bytes, not a spreadsheet.</strong> <code>head -n 3 partner.csv</code> shows <code>0040012345</code> in yesterday's file and <code>40012345</code> in a handful of today's rows. Opening the file in Excel would have hidden this, by converting both to the same display.</li>
<li><strong>Find which rows.</strong> A short Python script with the <code>csv</code> module lists rows whose account number does not match the padded pattern <code>^004[0-9]{7}$</code>: 2,031 of 50,000.</li>
<li><strong>Find the cause.</strong> The rows share one source: accounts corrected by hand at the partner that day, in a spreadsheet that was opened, edited and saved back as CSV.</li>
<li><strong>Fix the data and the process.</strong> The partner regenerates the file from its system; the agreement adds "never resaved from a spreadsheet"; RVW's loader now validates each row against the pattern and rejects the whole file, rather than loading rows that cannot match.</li>
</ol>
<p>The lesson is in step 1: inspect files with tools that show the text as it is (<code>head</code>, <code>cat -A</code>, which also shows invisible characters such as tabs and line endings, a text editor, or Python), never with the program most likely to have caused the problem.</p>

<h3 id="ex-choose">Choosing a format for each job</h3>
<p>RVW needs three new data flows. The choice follows the shape of the data and who reads it:</p>
''' + table(['Flow', 'Shape and reader', 'Choice'], [
    ['Daily readings to the billing partner', 'Tens of thousands of flat records a day (the lab\'s file holds 50,000); read by a program; the partner already loads CSV', 'CSV with the specification above, compressed'],
    ['Readings API for the customer portal (P02-T09)', 'One reading or a page of them, nested with links; read by JavaScript', 'JSON, identifiers as strings, described by an OpenAPI document, the standard description format for HTTP APIs (P02-T09)'],
    ['Pipeline settings for the meter-reading service (P07)', 'A few dozen nested settings; edited by people; reviewed in pull requests', 'YAML, with every non-numeric value quoted and loaded with a safe loader'],
], cls='tw wide') + '''
<p>XML is not chosen here, and that is not a judgement against it: if the billing partner\'s system had expected an XML message defined by an industry standard, XML with its XSD would be the right choice, because the standard decides.</p>
'''

S05 = '''<ol>
<li><strong>Follow an existing standard first.</strong> If the receiving system, the industry or the regulator already defines a format, use it.</li>
<li><strong>Match the shape.</strong> Flat records in bulk suit CSV; nested data and APIs suit JSON; configuration edited by people suits YAML; standards-based documents with strong schemas suit XML.</li>
<li><strong>Write the type rules down:</strong> identifiers, times, money, missing values, encoding and delimiters.</li>
<li><strong>Publish a schema</strong> and validate at both ends; add business-rule checks in code.</li>
<li><strong>Parse safely:</strong> standard libraries rather than hand parsing, <code>safe_load</code> for YAML, defusedxml for XML from outside.</li>
<li><strong>Size it and compress it</strong> when volume matters, and test with a sample file that holds the awkward cases.</li>
</ol>
<p><em>Worked:</em> RVW's 50,000 readings measured in each format (capture below). As JSON they are 8.60 MB, three times the 2.85 MB CSV, because every record repeats every key name; XML is similar at 8.10 MB. Compressed with gzip, a standard compression tool, the gap almost closes: 371 KB for CSV, 425 KB for JSON, 15% more. The sample data is very uniform (sequential numbers, one timestamp, one source, and synthetic serials), which flatters compression; real feeds compress less. For a daily file of this size, the difference is about 54 KB a day, under 20 MB a year: not a reason to choose CSV over JSON. For a feed sent every minute to many receivers, or stored for years uncompressed, three times the size is a real cost, and compression or the leaner format should be part of the design.</p>
''' + block('50,000 readings in each format, raw and compressed · real capture, python:3.15-slim, 15 Dec 2026', 'shell',
            cap('c09_sizes.txt', marks={' 2850059 readings50k.csv': 1, ' 8600003 readings50k.json': 2, ' 370664 readings50k.csv.gz': 3, ' 425326 readings50k.json.gz': 4})) + \
    mtable([
        (1, 'CSV', 'Names appear once, in the header'),
        (2, 'JSON', 'Every record repeats every key, with quotes and indentation: about three times larger'),
        (3, 'CSV compressed', 'gzip removes most of the repetition: 13% of the original'),
        (4, 'JSON compressed', 'Only 15% larger than compressed CSV, because repeated keys compress very well'),
    ])

S06 = fcard('f-norway', 'A configuration value turns into true or false', 'Silent',
            '<p>A service configured for Norway behaves as if no country were set; or a feature flag written <code>on</code> is read correctly, but a site code <code>NO</code> or a setting <code>off</code> is not.</p>',
            '<p>The YAML file has unquoted values that YAML 1.1 parsers, including PyYAML, read as booleans: <code>yes</code>, <code>no</code>, <code>true</code>, <code>false</code>, <code>on</code> and <code>off</code>, in lower case, Title case or UPPER case (the YAML 1.1 specification adds <code>y</code> and <code>n</code>, though PyYAML does not). The code receives <code>False</code> where it expected text.</p>',
            '<p>Load the file with <code>yaml.safe_load</code> and print <code>type()</code> of the value: <code>bool</code> confirms it.</p>',
            '<p>Quote the value in the file: <code>country: "NO"</code>.</p>',
            '<p>Quote every non-numeric value in configuration; validate configuration against a schema that requires strings where strings are meant; prefer YAML 1.2 parsers for new tools.</p>') + \
    fcard('f-precision', 'Identifiers change by one in the browser', 'Silent',
          '<p>A customer portal shows the billing partner\'s payment references, and some differ in the last digit from the ones in the partner\'s records. Links to some payments return "not found".</p>',
          '<p>The partner\'s API sends its 64-bit references as JSON numbers. JavaScript reads every number as a 64-bit float, which holds whole numbers exactly only up to 2<sup>53</sup>, so larger identifiers are rounded to the nearest number it can hold.</p>',
          '<p>Compare the raw response body, for example in the browser\'s network view or with <code>curl</code>, with what the page shows: the text is right; the displayed value is not.</p>',
          '<p>Send identifiers as strings in JSON, and change the API with a version or a new field so existing clients are not broken.</p>',
          '<p>Make "identifiers are strings" a rule in the API design guidelines and in the schema (<code>"type": "string"</code>).</p>') + \
    fcard('f-codes', 'Meter location codes turn into dates', 'Silent',
          '<p>A list of meter location codes, kept by a field team and loaded each week, starts producing unknown locations. Codes such as <code>MAR10</code> and <code>SEP1</code> are missing, and the loaded file holds dates in their place.</p>',
          '<p>The team opens the list in Excel to add new codes and saves it as CSV. Excel\'s automatic conversion reads codes of letters and digits that look like dates as dates, so <code>MAR10</code> becomes 10 March, and saving writes the date back in place of the code.</p>',
          '<p>Search the raw file for values that match a date rather than the code pattern, and compare with the version before the last edit in its history.</p>',
          '<p>Restore the codes from the previous version or the source system, and reload.</p>',
          '<p>Give the list a pattern check at load time (<code>^[A-Z]{3}[0-9]{1,3}$</code>) that rejects the file; maintain reference lists in a tool that keeps every column as text, or import with column types set to text; switch off Excel\'s date conversion (Microsoft 365 lets a user turn off "Convert continuous letters and numbers to a date").</p>') + \
    fcard('f-dates', 'Readings dated in the wrong month', 'Silent',
          '<p>A batch of readings submitted on 2 December appears as 12 February. Others from the same file look right.</p>',
          '<p>The file carries dates as <code>02/12/2026</code>. One system writes day/month/year, as in the UK; the reading code, or a library default, assumes month/day/year, as in the US. Every date whose day is 12 or less is swapped, unless day and month are equal; dates with a day above 12 are rejected, because there is no month 13.</p>',
          '<p>Look for dates with a day above 12: if they fail or are swapped while others load, the order is ambiguous. Check which format string the parser uses.</p>',
          '<p>Re-read the batch with the correct format and correct the stored dates.</p>',
          '<p>Exchange dates and times only as ISO 8601 (<code>2026-12-02</code>, or with time and <code>Z</code>), which has one reading, and reject anything else at the edge.</p>')

S07 = ap('Hand parsing', 'Parsing formats with split and regular expressions',
         'the format is simple enough that a split on commas or a regular expression over the XML will do.',
         'it works on the sample and fails on the first quoted comma, line break in a field, namespace prefix or reordered attribute; the failures are silent column shifts and missing data, not errors.',
         'use the standard library or a maintained parser for every format: <code>csv</code>, <code>json</code>, a YAML safe loader, an XML library with namespace support.') + \
    ap('Spec by example', 'The sample file is the specification',
       'both sides can see the sample, so the format is obvious and nothing needs writing down.',
       'the sample has no commas in addresses, no missing values, no large identifiers and no awkward dates, so each side guesses differently about the cases it does not show. The guesses meet in production.',
       'write the type rules, encoding and delimiter down, publish a schema, and make the sample file deliberately include every awkward case.') + \
    ap('One format for everything', 'Forcing every flow into one format',
       'the organisation standardised on one format, so every interface should use it.',
       'nested data is flattened into dozens of CSV columns, or bulk exports are written as JSON three times larger than needed; configuration is written as XML that nobody wants to edit.',
       'standardise the rules (identifiers, times, encoding, validation) and choose the format per flow by shape and reader, as in <a href="#ex-choose">Section 04</a>.')

S08 = '''<p>Reviewing an interface or a supplier\'s data handling, an architect can check the format decisions in this order.</p>
<ol class="diag">
<li><p class="dq">Is the format written down?</p>The interface specification: format, dialect, encoding, delimiter, field types<p class="dread"><b>Judge:</b> every field has a type rule; identifiers, times, money and missing values are explicit. "See the sample" is a finding.</p></li>
<li><p class="dq">Is there a schema, and who checks it?</p>JSON Schema or XSD files; where validation runs on each side<p class="dread"><b>Judge:</b> one published schema, validated by sender and receiver, with failures rejected rather than partly loaded.</p></li>
<li><p class="dq">How are identifiers carried?</p>Sample messages; the schema\'s types for keys and references<p class="dread"><b>Judge:</b> strings, with patterns. Numbers for identifiers will eventually lose digits or zeros.</p></li>
<li><p class="dq">Which parsers read outside data, with which settings?</p>Search the code for <code>yaml.load</code> with <code>Loader=yaml.Loader</code> or <code>UnsafeLoader</code> (PyYAML 6 requires the loader argument, so the loader named is what matters), <code>resolve_entities</code>, XML parsers without defusedxml, and <code>split(",")</code><p class="dread"><b>Judge:</b> safe loaders and hardened XML parsing at every trust boundary; no hand parsing.</p></li>
<li><p class="dq">Do people open these files?</p>The operating procedure; who receives exports<p class="dread"><b>Judge:</b> interface files are never resaved from spreadsheets; exports for people neutralise formula characters.</p></li>
<li><p class="dq">Does the test data include the awkward cases?</p>The sample and test files<p class="dread"><b>Judge:</b> commas and line breaks in fields, maximum values, large identifiers, empty optional fields, non-ASCII names.</p></li>
</ol>
'''

S09 = '''<p><strong>Security.</strong> A parser is the first code to handle data from outside, so format features become attack routes. XML external entities can read files and reach internal addresses; nested entities can exhaust memory; unsafe YAML loading can run code; CSV fields beginning with <code>=</code> can run formulas in the spreadsheet of whoever opens an export. Use defusedxml for XML from outside, <code>safe_load</code> for YAML, neutralise formula characters in exports for people, and set size limits on documents before parsing them. Files also leak data: free-text fields such as notes often hold personal data, and every copy of an export is a copy of that data.</p>
<p><strong>Cost.</strong> Verbose formats cost storage, transfer and parsing time. From <a href="#decision">Section 05</a>, JSON is three times the size of CSV uncompressed but only 15% larger compressed, so for most flows compression matters more than the choice of format. Cloud providers charge per gigabyte for data leaving a region (the register lists Azure's data transfer prices), so a large, frequent feed should be compressed as a matter of course. The larger cost is usually people\'s time reconciling data that two systems read differently, which the type rules in <a href="#ex-spec">Section 04</a> prevent.</p>
<p><strong>Compliance.</strong> UK government guidance for APIs asks for JSON over HTTPS, described with OpenAPI, and the government\'s Data Standards Catalogue for common fields (register). The Service Standard asks services to use open standards (point 13, P02-T03). Formats that carry personal data are subject to the UK GDPR wherever the file goes: minimise the fields, avoid free text where a code will do, and control where exports are stored and who receives them (P03-T10). Regulated industries add their own formats; payments, for example, use XML messages defined by ISO 20022.</p>
'''

S10 = '''<div class="project"><span class="tag">Project · 60 minutes · £0</span>
<h3 id="proj">rvw-tools: a readings converter</h3>
<p class="pmeta">Needs: the lab image and libraries from <a href="#c-lab">Section 01</a> (or Python 3.15 with PyYAML; jsonschema and lxml for the checks), and your <code>rvw-tools</code> from P02-T04, on a new branch. Add <code>PyYAML</code> to the project\'s dependencies and re-lock (pip freeze, or <code>uv add pyyaml</code>).</p>
<ol class="psteps">
<li>Save the file below as <code>readings.csv</code>.
''' + block('readings.csv', 'csv', src('project_readings.csv')) + '''</li>
<li>Write <code>rvw_tools/convert.py</code> with a <code>main(argv)</code> that takes the file name and <code>--to json|yaml|xml</code> with <code>argparse</code> (<code>choices=</code> makes argparse reject anything else).</li>
<li>Read the CSV with <code>csv.DictReader</code> into a list of dicts, deciding each type: <code>account_number</code>, <code>meter_serial</code>, <code>read_at</code> and <code>source</code> stay strings; <code>register_litres</code> becomes an <code>int</code>.</li>
<li>Write JSON with <code>json.dumps(rows, indent=2, ensure_ascii=False)</code>. Write YAML with <code>yaml.safe_dump(rows, sort_keys=False)</code> and look at which values it quotes, and why.</li>
<li>Write XML in the namespace <code>urn:rvw:readings:1</code>, matching <code>readings.xsd</code> from <a href="#c-schema">Section 01</a>: a <code>readings</code> root, one <code>reading</code> per record with <code>account</code> and <code>source</code> attributes and <code>meter</code>, <code>litres</code> and <code>readAt</code> elements. <code>xml.etree.ElementTree</code> with <code>ET.register_namespace</code> and <code>ET.indent</code> is enough.</li>
<li>Print the result to standard output; log and exit with 2 if the file cannot be read or a column is missing. Run all three conversions; a correct solution prints the output below.
''' + block('Expected output · real capture of the reference solution, python:3.15-slim, 15 Dec 2026', 'shell',
            cap('c08_project_key.txt', marks={'"account_number": "40012345"': 1, '"register_litres": 481345': 2, "- account_number: '40012345'": 3, "read_at: '2026-12-01T08:05:00Z'": 4, '<readings xmlns="urn:rvw:readings:1">': 5})) + \
    mtable([
        (1, 'Identifier as a string', 'Quoted in JSON, so no reader can treat it as a number'),
        (2, 'Litres as a number', 'An integer, as the data model says'),
        (3, 'YAML quotes it', 'PyYAML\'s safe writer quotes the account number because, unquoted, it would be read back as an integer'),
        (4, 'And the time', 'Quoted too: unquoted, a YAML parser would turn it into a datetime'),
        (5, 'Namespace', 'Declared once on the root, so every element belongs to it'),
    ]) + '''</li>
<li>Prove it: load your JSON output and your YAML output back in Python and check they are equal; validate each JSON record against <code>reading.schema.json</code> and the XML against <code>readings.xsd</code>, both shown in <a href="#c-schema">Section 01</a>. Commit, push and open a pull request.</li>
</ol>
<div class="deliv"><b>Deliverable:</b> a pull request in <code>rvw-tools</code> adding <code>rvw_tools/convert.py</code> and the dependency, with the three outputs and the result of the round-trip and schema checks in the description.</div>
</div>
<p>The expected output comes from running a reference solution in the lab image on 15 December 2026; its JSON and YAML outputs load back equal, every JSON record passes the schema, and the XML passes the XSD. The reference code is kept in the build record, not on this page.</p>
'''

S11 = scen('Retail', 'Barcodes that became 5.01E+12',
           'an online retailer\'s merchandising team exported 12,000 products to CSV, corrected prices in a spreadsheet and uploaded the file back to the catalogue.',
           'only the price column had changed, because that was the only column anyone edited, so the upload could be trusted to update prices.',
           'Excel shows numbers of 12 or more digits in scientific notation, so the 13-digit barcodes appeared as 5.01E+12, and saving wrote many of them back that way. The real failure was in the upload: it created any barcode it did not recognise as a new product, with no check on how many rows matched the existing catalogue.',
           '12,000 rows; about 3,400 barcodes altered; 3,400 empty new products created; a day of orders failing to match stock before the catalogue was restored from backup.',
           'a bulk update should report how many rows match existing records and refuse to run when the match rate falls below what the change implies. A price update that matches 72% of products is not a price update. Controls on the receiving side catch what no one can stop people doing to a file.') + \
    scen('Financial services', 'The payment run that found nothing to pay',
         'a credit union\'s supplier payments were generated as XML in a payments standard and read back by an internal reconciliation job. After an upgrade, the bank\'s portal accepted the files, but the reconciliation reported no payments.',
         'the upgrade had broken payment generation, because the reconciliation showed zero payments.',
         'payments were generated correctly. The upgrade moved to a newer version of the standard, whose files declare a different namespace URI. The reconciliation searched for elements in the old namespace, found none, and reported zero without error.',
         'one namespace string; three days of reconciliation reports showing nothing; a manual check of 1,800 payments.',
         'a namespace is part of every element\'s name. Treat a change of namespace as a change of format, test consumers against it, and make readers fail loudly when they find no records where some were expected.') + \
    scen('Public sector', 'The dashboard that broke on NaN',
         'a government agency published a JSON feed of service statistics for a public dashboard. One morning the dashboard showed nothing at all.',
         'the feed was down, because the dashboard could not load it.',
         'the feed was up and returning data. One statistic had no data that day and was computed as NaN, and Python\'s <code>json</code> module wrote it as <code>NaN</code>, which is not valid JSON. The browser\'s JSON parser rejected the whole document, so every chart failed, not just one.',
         'one missing value; one invalid token; every chart on the dashboard blank for half a day.',
         'write JSON with <code>allow_nan=False</code> and represent missing values as <code>null</code>, agreed in the schema; validate the output before publishing, as well as the input.')

S12 = myth('The order of keys in a JSON object is part of the data.',
           'RFC 8259 calls an object an unordered collection. Python and most tools keep the order they read, but a reader or a gateway may reorder keys, so code must look values up by name, and tests should compare parsed values, not the text of two documents.') + \
    myth('YAML is just JSON with indentation.',
         'YAML can represent the same data, but it guesses the type of unquoted values, and the rules differ between YAML 1.1 and 1.2. JSON never guesses: text is always in quotes.') + \
    myth('XML is obsolete.',
         'It is less common for new web APIs, but it remains the format of many industry and government standards, including payments, and it has a mature, typed schema language.') + \
    myth('A file that passes its schema is correct.',
         'A schema checks shape and types. Whether the reading is lower than the last one, or the account exists, are business rules that code must check as well.') + \
    myth('CSV is a standard everyone follows.',
         'RFC 4180 describes common practice, but delimiters, quoting, encodings and line endings vary between tools and countries. Every CSV interface needs its dialect written down (P01-T02 covered the encoding half).')
