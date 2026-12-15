from kit import *

S02 = '''<p>An architect's designs reach users only through a team's delivery lifecycle. A design that ignores it either never gets built or gets built differently: the decisions that were supposed to be made up front are made in a sprint by whoever needs an answer that afternoon. To influence what is built, an architect has to work inside the team's rhythm: put design work on the backlog as enablers and spikes, write or review stories an engineer can estimate, take part in refinement, sprint reviews or PI planning, and know which decisions must be settled before which sprint.</p>
<p>The lifecycle also shapes the architecture itself. A team releasing every two weeks needs automated tests, a pipeline (the automated steps that build, test and deploy each change, P07) and services that can be deployed separately; a programme governed by annual gates will be pushed towards large releases and big designs. Reading a team's board tells an architect where work is stuck, and Little's law turns that into a number a sponsor can act on. In UK public-sector roles, the GOV.UK phases and the Service Standard decide when architecture decisions are assessed and by whom, and job descriptions for those roles expect a candidate to know them.</p>
'''

S03 = '''<ol>
<li><strong>How long from deciding to build something until a real user uses it?</strong> The length of the feedback loop matters more than the name of the method.</li>
<li><strong>How much work is in progress, and how old is the oldest item?</strong> High WIP and old items explain slow delivery better than effort does.</li>
<li><strong>What does "done" include?</strong> If it stops short of tested, merged and deployable, the undone work is hiding somewhere.</li>
<li><strong>Where is the architecture work on the backlog?</strong> If enablers and spikes are invisible, they are either not happening or eating feature time unseen.</li>
<li><strong>Which decisions must be made before which sprint, and who makes them?</strong> Architecture that arrives after the code is a review, not a design.</li>
</ol>
<p>The beginner's mistake is to treat a method as a set of ceremonies to perform: stand-ups held, points estimated, a board on the wall, and nothing reaches users any faster. Experienced architects look at flow and feedback: how much is started, how long it takes to finish, and how soon anyone learns whether it was right.</p>
<div class="callout frame" id="expert-frame"><div class="clabel">Expert frame</div>
<p>A team's board is a motorway. Throughput is the number of cars that leave per hour; WIP is the number on the road. Below capacity, adding cars adds traffic; past it, every extra car slows all the others, and the road carries fewer than before. A WIP limit is the traffic light on the slip road: it holds cars back for a moment so that the road keeps moving.</p>
<p class="limit"><b>Where the analogy breaks:</b> cars are alike and keep to their lanes; work items differ wildly in size, and people can leave their own item to help finish someone else's. That is why a team can do better than a road: swarming on the oldest item clears the jam in a way cars never can.</p>
</div>
'''

S04 = '''<h3 id="ex-split">Splitting an epic into stories</h3>
<p>RVW's field engineers replace about 900 meters a month. Today they write the old meter's last reading and the new meter's serial number on paper, and the office types them in a week later; until then, a new meter's first reading can be rejected as impossibly low and sent to manual review. The epic: <em>As a field engineer, I want to record a meter replacement on site, so that the customer's next reading is accepted and billed correctly.</em> It is too big for one sprint. Split by workflow step and by business rule, it becomes:</p>
''' + table(['#', 'Story', 'Split by', 'INVEST check'], [
    ['1', 'As a field engineer, I want to record the old meter\'s final reading and the new meter\'s serial number on my handheld, so that the office no longer retypes paper forms', 'Workflow step: capture', 'Valuable alone: removes rekeying. Small: one form'],
    ['2', 'As a billing officer, I want a replaced meter\'s first reading accepted even though it is lower than the last, so that the customer is not sent an estimate', 'Business rule', 'Independent of 1 if replacements can also be keyed in the office. Testable with readings 98,000 then 120'],
    ['3', 'As a field engineer, I want to record a replacement with no signal and have it sent when I am back in coverage, so that rural jobs are not lost', 'Data and conditions: offline', 'Valuable on its own for about a fifth of jobs. Estimable only after a spike on the handheld\'s storage'],
    ['4', 'As a customer, I want a text message when my meter has been replaced, so that I know why my reading starts from zero', 'Interface: notification', 'Negotiable: email or text is open. Small'],
    ['5', 'As a billing officer, I want a report of replacements with no final reading, so that I can chase the missing ones', 'Exception path', 'Valuable once 1 is live. Testable from a known list'],
], cls='tw wide') + '''
<p>Each story is a thin slice that a user could notice. A split by layer, such as "build the replacements table", "build the API" and "build the handheld screen", would have produced three items none of which anyone could use or test alone. Story 3 also shows where an architect contributes: the team cannot size it until a spike answers whether the handheld can queue records safely while offline.</p>

<h3 id="ex-flow">Using Little's law on a slow team</h3>
<p>The integration team's sponsor asks why a small change takes a month. The capture in <a href="#c-little">Section 01</a> answers it: throughput is 6.2 items a week, average WIP is 25.1, so the average item takes 25.1 ÷ 6.2 ≈ 4.0 weeks. The team is not lazy; it has four weeks of work open at once. The sponsor wants about two weeks.</p>
<ol>
<li><strong>Work out the WIP that gives the target.</strong> WIP = throughput × cycle time = 6.2 × 2 ≈ 12.4, so a limit of 12 items across "In progress" and "Review".</li>
<li><strong>Get there without stopping work.</strong> Start nothing new until open items fall below 12. Developers who would have started something help finish the oldest items first: RVW-371 at 41 days, then RVW-369 and RVW-372.</li>
<li><strong>Check the side effect.</strong> Throughput should hold or rise, because less switching between items wastes less time. If it falls, the limit is too tight for the team's mix of work.</li>
<li><strong>Forecast from it.</strong> The 30 items on the "Next" list will take about 30 ÷ 6.2 ≈ 4.8 weeks to clear at the current rate. Quote the 85th-percentile cycle time, not the average, when someone asks how long one item will take.</li>
</ol>
<p>The answer to the sponsor fits in one sentence: "We have twice as much open as we can finish in two weeks; we will stop starting and finish first." That sentence is an architect's kind of argument: a model, a number and a decision.</p>

<h3 id="ex-spike">Framing a spike and an enabler</h3>
<p>Story 3 needs an answer before it can be sized: can the handheld store replacement records safely while offline and send them later? The architect writes a spike and, depending on its answer, an enabler.</p>
''' + block('Spike and enabler on the backlog · worked example', 'text', from_text('''SPIKE RVW-412  Can the handheld queue records while offline?
  Question:   Can the handheld app store replacement records with no signal,
              survive a restart, and send each record exactly once later?
  Timebox:    3 days, 2 developers
  Done when:  a yes/no answer, with the evidence, written up as an
              architecture decision record; the throwaway code is deleted
  Not in:     building the feature

ENABLER RVW-413  Offline queue for handheld submissions (only if RVW-412 says yes)
  Why:        story 3 (offline replacements) and next quarter's offline readings
  Acceptance: Given the handheld has no signal
              When an engineer saves 20 records and restarts the device
              Then all 20 are sent once when signal returns, and none twice''', marks={'Question:': 1, 'Timebox:': 2, 'Done when:': 3, 'Why:': 4, 'Acceptance:': 5}, all_out=True)) + \
    mtable([
        (1, 'One question', 'A spike with three questions never finishes; split it'),
        (2, 'Timebox', 'Fixed time, not fixed scope. If 3 days is not enough, that is itself an answer to bring back'),
        (3, 'Ends in a decision', 'An architecture decision record (ADR) is a short document recording a decision, its context and its consequences; P05 covers them. Spike code is not production code'),
        (4, 'Why, in feature terms', 'An enabler is ordered against features, so it must say which features it unblocks'),
        (5, 'Testable like a story', 'Enablers have acceptance criteria and meet the definition of done like everything else'),
    ]) + '''
<p>Three days of the spike cost far less than a sprint spent building an offline feature on a handheld that turns out to lose records on restart.</p>
'''

S05 = '''<ol>
<li><strong>Start from the feedback loop you need.</strong> If users' needs are uncertain, the lifecycle must put working software in front of them within weeks. If the requirement is fixed by law or physics, a sequence with gates may be fine.</li>
<li><strong>Look at the shape of the work.</strong> Planned product work with a goal suits Scrum's sprints; a stream of requests of different sizes (support, operations, platform requests) suits Kanban's flow. Many teams use sprints with WIP limits.</li>
<li><strong>Count the people who depend on each other.</strong> One to three teams can coordinate through a shared backlog and joint reviews. A scaling framework earns its overhead only when many teams depend on each other every few weeks.</li>
<li><strong>Write down the definition of done and the board's policies.</strong> They are the parts that stop "done" meaning different things to different people.</li>
<li><strong>Put architecture on the backlog.</strong> Enablers and spikes, ordered with features and visible to the Product Owner.</li>
<li><strong>Measure flow from the start:</strong> throughput, cycle time, WIP and item age, so later arguments are about data.</li>
</ol>
<p><em>Worked:</em> RVW's meter-reading work has three teams of eight: the integration team, a customer-portal team and a platform team, 24 people in all. The portal team works on a product with a clear goal and changing user needs: Scrum with two-week sprints. The platform team takes requests from both others, of very different sizes: Kanban with a WIP limit. Does the group need SAFe? A release train is typically 50 to 125 people; at 24 there is no train to form. Instead, the three teams hold a joint planning session every six weeks, review each other\'s dependencies there, and keep platform enablers on the platform team's board with the requesting team named. The cost of that session is three hours for 24 people, 72 person-hours every six weeks, against two days for every person on a train.</p>
'''

S06 = fcard('f-velocity', 'Velocity keeps rising, but no more reaches users', 'Gradual',
            '<p>Sprint after sprint, the team completes more story points. Releases, defects fixed and user-visible changes stay the same.</p>',
            '<p>Points became a target, compared across teams or tied to a supplier\'s performance measure. The team, reasonably, sizes the same work larger. The measure inflated; the output did not change.</p>',
            '<p>Compare points per sprint with items finished per sprint and with cycle time over the same months. Re-estimate an old reference story: if it now gets twice the points, the scale has moved.</p>',
            '<p>Stop reporting points outside the team. Report throughput and cycle time instead, which cannot be inflated without finishing more.</p>',
            '<p>Treat estimates as a planning aid owned by the team, never as a productivity or contract measure.</p>') + \
    fcard('f-done', 'Every sprint is "done", but releases take another six weeks', 'Silent',
          '<p>Sprint reviews show completed stories. Yet each release needs a "hardening" period of testing, fixing and integration before it can go live.</p>',
          '<p>The definition of done stops short of releasable: it excludes integration with other systems, performance testing or deployment. That undone work piles up, unseen, and is paid for at release time with interest.</p>',
          '<p>List what happens between a story being "done" and being live. Count defects found in hardening that belong to stories marked done weeks earlier.</p>',
          '<p>Move the missing steps into the definition of done one at a time, automating them as you go (P07), until "done" means "could be released".</p>',
          '<p>Write the DoD as "releasable", and track the undone work openly while the team builds the ability to meet it.</p>') + \
    fcard('f-wip', 'Everyone is busy, and nothing finishes', 'Gradual',
          '<p>Every developer has three or four items open. The board\'s "In progress" column is long, items wait in "Review" for days, and urgent requests are started on top of everything else.</p>',
          '<p>No WIP limit. Each new start adds to the queue and switching between items wastes time, so by Little\'s law cycle time grows with every item started.</p>',
          '<p>Count WIP and throughput for the last eight weeks and divide: if WIP ÷ throughput matches the cycle time people complain about, this is the cause. List items by age.</p>',
          '<p>Set a WIP limit below today\'s WIP, stop starting, and finish the oldest items first, pairing on them if needed.</p>',
          '<p>Keep WIP limits on the board, review item age at every daily meeting, and give urgent work its own small, explicit lane.</p>') + \
    fcard('f-runway', 'Every new feature starts with weeks of plumbing', 'Gradual',
          '<p>Feature estimates keep growing because each one needs new infrastructure first: a new queue, a new way to authenticate, a new data feed. Teams solve the same problem differently.</p>',
          '<p>The architectural runway has run out. Enablers were never ordered against features, so foundations were built inside features, one at a time, in a hurry.</p>',
          '<p>Look at the last ten features: how much of each was foundation work? Look for repeated or conflicting solutions to the same technical need.</p>',
          '<p>Make the shared need an enabler, ordered on the backlog with the features it unblocks named, and build it once.</p>',
          '<p>Review upcoming features with the architect during refinement, and keep a few sprints of runway ahead, not years.</p>')

S07 = ap('Agile in the middle only', 'Water-Scrum-fall',
         'teams can work in sprints while requirements, funding and release stay as they were: a big requirements phase first, a single release at the end.',
         'the sprints produce increments nobody outside the team sees until the final release, so the feedback loop is as long as waterfall\'s, with Scrum\'s overheads added. Requirements written a year ago are built faithfully and wrongly.',
         'release to real users as early as the setting allows (private beta, a pilot site, one district), fund the team rather than a fixed scope, and let the backlog change as users are heard.') + \
    ap('Horizontal slices', 'Stories split by layer',
       'splitting a feature into "database", "API" and "screen" stories makes it easier to share among specialists.',
       'no story delivers anything usable, so none can be demonstrated or tested end to end; integration happens at the end, where problems are costliest, and the team cannot reorder work by value.',
       'split by workflow step, business rule or data case so that each story crosses every layer thinly; give specialists tasks within those stories.') + \
    ap('Framework first', 'Adopting the whole scaling framework on day one',
       'a large framework, implemented in full, will make a 120-person group behave like a well-run organisation.',
       'a portfolio layer, lean budgets and two trains\' worth of roles arrive before either train can run a planning event well. For 120 people at two days each, one planning event costs 240 person-days, every quarter, whether or not the teams beneath it can finish small items.',
       'start with team-level practice that works (small items, WIP limits, a real definition of done), add cross-team coordination only where dependencies hurt, and adopt framework parts to solve named problems.')

S08 = '''<p>An architect is often asked to assess a delivery team: for a supplier review, a stalled programme, or before relying on the team to build a design. Each step is one question, where to look, and how to judge what you find.</p>
<ol class="diag">
<li><p class="dq">What happens to an idea between "agreed" and "in users' hands"?</p>Walk one recent change from request to live, with dates for each step<p class="dread"><b>Judge:</b> most of the time should be work, not waiting. Weeks in a queue before starting, or after "done" before release, are the findings.</p></li>
<li><p class="dq">How much is open, and how old is it?</p>The board, or an export of it: count open items, list them by age, and count items finished per week over two months<p class="dread"><b>Judge:</b> WIP ÷ throughput gives the cycle time to expect; old items near the top of the age list show where work gets stuck.</p></li>
<li><p class="dq">What does done mean here?</p>The written definition of done, then three items marked done last sprint: are they merged, tested and deployable?<p class="dread"><b>Judge:</b> a DoD that stops short of releasable means hidden work and a hardening phase; a missing DoD means "done" is a matter of opinion.</p></li>
<li><p class="dq">Can an engineer estimate the stories?</p>Five stories from the top of the backlog, with their acceptance criteria<p class="dread"><b>Judge:</b> vertical slices with Given/When/Then criteria pass; tasks disguised as stories, or stories with no criteria, mean sizing is guesswork.</p></li>
<li><p class="dq">Where is the architecture work?</p>Enablers and spikes on the backlog; architecture decision records; who attends refinement<p class="dread"><b>Judge:</b> visible, ordered technical work with named reasons. None at all usually means it is done unseen inside features, or not at all.</p></li>
<li><p class="dq">What do the reported measures reward?</p>The reports that go to sponsors or into a contract<p class="dread"><b>Judge:</b> throughput, cycle time and outcomes are hard to game; story points and utilisation are easy to inflate and reward the wrong behaviour.</p></li>
</ol>
'''

S09 = '''<p><strong>Security.</strong> Security work belongs inside the lifecycle, not at its end. Put the checks that apply to every item in the definition of done, such as passing the dependency and secret scans (P07-T06). Write the security requirements of a particular story as acceptance criteria, including the abuse cases: "Given I am signed in as the customer for account 40012345, When I submit a reading for a meter that is not on my account, Then it is refused and the attempt is logged". Larger pieces of security work, such as threat modelling a new interface (working out how it could be attacked, P06-T04), go on the backlog as enablers. A penetration test (an authorised, simulated attack) only at the end of a long project finds problems when they are most expensive to fix.</p>
<p><strong>Cost.</strong> A team's cost is mostly people, so time is money in a direct way. At an illustrative blended rate of £550 a day, RVW's eight-developer team costs 8 × £550 × 10 = £44,000 a two-week sprint. The spike in <a href="#ex-spike">Section 04</a>, two developers for three days, costs £3,300. Each week the integration team\'s average item waits in progress beyond the two-week target is a week its value is not earned: <em>cost of delay</em>, the money lost by delivering later, is often larger than the build cost. Planning events cost real money too: a release-train PI planning for 100 people over two days is 200 person-days, about £110,000 at the same rate, and should pay for itself in avoided rework. Contract form matters: fixed-price contracts suit waterfall's fixed scope, while agile delivery is usually bought as time and materials (paying for the time spent) or by capped phases, with the scope managed through the backlog.</p>
<p><strong>Compliance.</strong> UK central government services are assessed against the Service Standard at the phase transitions in <a href="#c-gds">Section 01</a>, and those assessments often decide whether spending is approved. A data protection impact assessment (DPIA), required by the UK GDPR (the UK's data protection law) for processing likely to be high-risk, should start in discovery or alpha, when its findings can still change the design. Point 12, making new source code open, means a public repository: everything in P02-T02 about secrets applies from the first commit. Regulated organisations such as water companies may also need evidence that changes were reviewed and approved; a pull request linked to a story with acceptance criteria and a definition of done is that evidence.</p>
'''

S10 = '''<div class="project"><span class="tag">Project · 45 minutes · £0</span>
<h3 id="proj">Write the stories for "customer submits a meter reading"</h3>
<p class="pmeta">Needs: a text editor, and your own copy of rvw-tools from P02-T02 for the last step. No software to install. The deliverable is the story set, committed to <code>docs/</code>.</p>
<ol class="psteps">
<li>Write the epic in one sentence: <em>As a customer, I want to submit my meter reading, so that my bill uses my real usage, not an estimate.</em> List, in a few words each, the ways a customer might do it and the things that can go wrong. (5 minutes)</li>
<li>Split it into exactly five stories. Use at least three different ways of splitting from <a href="#c-stories">Section 01</a>: workflow step, business rule, data case, interface, simple before complex. Do not split by layer. (10 minutes)</li>
<li>Check each story against INVEST in a small table, one column per letter. Rewrite any story that fails a letter, and say what you changed. (5 minutes)</li>
<li>Write acceptance criteria for each story in Given/When/Then form, with concrete values: at least two scenarios per story, and at least one of them an exception (a lower reading, a reading far too high, a meter that does not belong to the customer, the service unavailable). Check each Then against the validation rules in <code>rvw_data_model.md</code>: a reading far too high, for example, is accepted and flagged unusual, not rejected. (10 minutes)</li>
<li>Write a definition of done for <code>rvw-tools</code> of five to seven lines. It must mean "could be released", not "the code is written". (5 minutes)</li>
<li>Estimate the five stories by relative sizing. Pick the one you understand best as the reference and call it 2; size the others against it on the scale 1, 2, 3, 5, 8, 13. For any story you size 8 or more, write the question that would make it smaller, and say whether it needs a spike. (5 minutes)</li>
<li>Commit the set as <code>docs/stories.md</code> on a branch of your <code>rvw-tools</code> and open a pull request into <code>main</code>. The description should say why these five, in this order. (5 minutes)</li>
</ol>
<div class="deliv"><b>Deliverable:</b> <code>docs/stories.md</code> in a pull request, containing the epic; five stories with the splitting method named for each; the INVEST table; Given/When/Then criteria; the definition of done; and the estimates with the reference story marked and any spike questions.</div>
</div>
<p><b>Self-check.</b> Read each story aloud to someone who is not technical: they should understand who benefits and why. Pick any acceptance criterion: could a tester run it without asking you anything? Cover the estimates and ask whether the smallest story could be released on its own; if not, the split is by layer somewhere.</p>
'''

S11 = scen('Financial services', 'Every gate passed, the wrong system built',
           'a building society replaced its mortgage-offer system as a 14-month waterfall programme. Requirements, design and build were each signed off at a gate on time, and the board was told the programme was green throughout.',
           'testing had found more defects than expected, so the test phase needed more time.',
           'user acceptance testing (UAT, where the business checks the system against its needs) in month 13 was the first time underwriters used the system. Several of their rules for offers had been written down as the analysts understood them, not as the underwriters applied them. The gates had checked that documents existed and were approved, not that the software did the right thing.',
           '14 months; first use by real users in month 13; five further months of rework; the old system kept running in parallel at extra cost.',
           'gates should require evidence of working software in users\' hands, even inside a sequential plan: demonstrate increments to the people who will use them, early and often.') + \
    scen('Public sector', 'The alpha prototype that became the beta',
         'a government agency\'s team built a convincing prototype of an online licence application in alpha. To save time, beta started from the prototype\'s code, and the team added features to it for six months.',
         'the beta assessment would be a formality, because user research results were strong.',
         'the prototype had been built to test ideas quickly: no automated tests, hard-coded settings, no audit logging. The beta assessment found the service could not show it was secure, reliable or maintainable (points 9, 11 and 14), and did not pass it.',
         'six months of features on a base not built to be kept; a three-month rebuild before reassessment.',
         'alpha code is for learning and should be thrown away. Plan beta as a real build, carry over the learning and the designs, and treat the assessments as checks along the way, not a final exam.') + \
    scen('Retail', 'Fast fixes, slow service',
         'an online retailer\'s platform team used Kanban for requests from product teams. Its board showed an average cycle time of two days, and the team was proud of it. Product teams complained that requests took a month.',
         'the product teams were exaggerating, because the board showed two-day turnaround.',
         'both were right. Cycle time ran from "started" to "done", but requests waited about four weeks in an unlimited "Requested" column before anyone started them. The team measured its own speed; the requesters experienced lead time.',
         'cycle time 2 days; lead time about 30 days; 70 requests waiting.',
         'measure lead time as well as cycle time, limit the queue as well as the work, and agree with requesters what may enter it, or they will route around the team.')

S12 = myth('Agile means no plan and no documentation.',
           'The Agile Manifesto values working software more than documentation, and responding to change more than following a plan; it says the plan and the documents still have value. Agile teams plan continuously and write the documents that someone will use, such as decision records and runbooks.') + \
    myth('Story points measure how long something takes.',
         'They are a team\'s relative size, mixing effort, complexity and uncertainty: a 5 for one person may take a day and for another a week, and an uncertain 3 may take longer than a well-understood 5. Duration comes from the team\'s throughput, not from the points.') + \
    myth('The Scrum Master is the team\'s project manager.',
         'The Scrum Guide gives the Scrum Master accountability for making Scrum effective: coaching, and removing obstacles. The Developers plan their own work, and the Product Owner decides its order. A Scrum Master who assigns tasks and chases status has become a manager in all but name.') + \
    myth('Kanban means no commitments and no deadlines.',
         'A Kanban team can make strong commitments, based on its history: a service level expectation such as "85% of requests finish within 21 days", and forecasts from throughput. It commits to how long items take rather than to a batch of scope per sprint.') + \
    myth('The definition of done and acceptance criteria are the same thing.',
         'Acceptance criteria are specific to one story and say what it must do. The definition of done applies to every item and says what finished means: reviewed, tested, merged and releasable. A story needs both.')
