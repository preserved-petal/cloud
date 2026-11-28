from pathlib import Path
from html import escape as E
from collections import defaultdict
import csv, json, math, re
from research_data import SOURCES, PROFILES

ROOT=Path(__file__).resolve().parent
source_map={s[0]:s for s in SOURCES}
def refs(*ids):
    return ' <span class="refs">'+', '.join(f'<a href="{E(source_map[i][2])}">[{i}]</a>' for i in ids)+'</span>'
def p(text):return '<p>'+text+'</p>'
def table(headers,rows,cls=''):
    return '<table class="'+cls+'"><thead><tr>'+''.join('<th>'+h+'</th>' for h in headers)+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+str(c)+'</td>' for c in row)+'</tr>' for row in rows)+'</tbody></table>'
sections=[]
def section(title,content):
    key='section-'+str(len(sections)+1)
    sections.append((key,title,content))

section('1. Executive assessment', '''
<div class="callout"><strong>Yes. Multiple existing platforms overlap materially with GCODE.</strong> Its individual components and major business-model patterns are established. The commercial opportunity is to serve a specific customer and outcome better, not to rely on the absence of competitors.</div>
<p><strong>The closest broad benchmarks are Unstop, Qollabb, Riipen and Practera.</strong> Unstop is the broad talent-and-engagement comparison. Qollabb is a particularly relevant India-based example of students, industry mentors, colleges and employers around projects. Riipen and Practera are strong references for institution-linked industry work. These are analytical comparisons, not a claim that their complete products are identical.</p>'''+refs('S01','S03','S04','S07','S09')+'''
<p><strong>For the live advisory offering, Topmate and Clarity are more immediate transactional comparisons.</strong> MentorCruise and GrowthMentor show recurring-access models; ADPList and Micromentor show the competitive pressure from free mentoring pathways. For Events, Devfolio, Devpost and HackerEarth overlap with challenges; Eventbrite overlaps with ticketing and event distribution.</p>'''+refs('S11','S17','S13','S15','S18','S20','S31','S33','S35','S37')+'''
<p><strong>GCODE currently presents two commercial building blocks, not the entire future ecosystem as an operating marketplace.</strong> Its UAT homepage says Advisory and Events are live and internships, jobs and projects follow later. This report consequently separates live-product competition from roadmap competition.</p>'''+refs('G01')+'''
<p><strong>Recommended strategic hypothesis:</strong> help a defined set of Indian startups or MSMEs turn a business problem into a scoped, expert-reviewed outcome, then connect suitable student teams and institutions where appropriate. Use useful events and advisory sessions as entry points into that relationship. This workflow is also partially served by Qollabb and Practera, so GCODE would still need to prove an advantage in its chosen sector, local network, delivery quality or speed.</p>
<p>The strongest next decision is which paying customer GCODE will serve first: an individual buying expert time, an institution buying a managed student programme, or a business/sponsor buying problem resolution and talent access. All three can eventually coexist, but each needs a different sales motion, service promise and cost model.</p>
'''+table(['Business question','Assessment','Implication'],[
['Does similar functionality exist?','Yes, across several mature categories.','Treat scheduling, directories, ticketing and listings as baseline capabilities.'],
['Does the five-stakeholder concept exist elsewhere?','Substantial overlap, particularly Qollabb, Riipen and Practera.','Do not use stakeholder breadth as proof of uniqueness.'],
['Is the 15% advisory model new?','No; Clarity publicly describes a 15% share.','Differentiate on demand and service quality, then compare all-in economics.'],
['Was an exact GCODE clone identified?','No exact equivalent was established in the reviewed sample.','This does not establish that none exists, or prove defensibility.'],
['Should GCODE stop because competitors exist?','No conclusion of that kind follows.','Competition validates categories, not GCODE’s demand or willingness to pay.'],
['What is the principal commercial risk?','Analyst assessment: weak demand density across too many use cases.','Start with one repeatable paid outcome and a concentrated network.'],
])+refs('G05','S17'))

section('2. Scope, evidence and confidence', '''
<p>This is a public-source competitive and business-model assessment dated <strong>28 November 2026</strong>, covering <strong>24 platforms and 48 primary-source pages</strong>. “Exhaustive” means a detailed comparison across the major relevant categories, not a mathematically complete census of every competitor worldwide.</p>
<p>GCODE was inspected directly in Chromium: the homepage, Advisory and Events explanations, all five audience pages, signup and the UAT event listing. The general web retrieval tool could not access the UAT homepage; browser observations were therefore saved separately. Competitor evidence comes from official product, pricing, policy and help pages, with index-only access explicitly identified where direct retrieval failed.</p>
<p><strong>Four evidence labels:</strong> Observed = rendered in this browser session; Claimed = a platform’s own public statement; Inference = the interpretation in this report; Hypothesis = an unvalidated proposal or numerical scenario. A public feature claim does not establish that its backend workflow works, that customers use it, or that it is profitable.</p>
<p>No competitor accounts were purchased, no test transactions were made and no private competitor analytics or financials were accessed. Internal GCODE revenue, active-user cohorts, conversion, costs, funding, market share and partner contracts were not supplied. This report does not invent those numbers or infer traction from profile counts and logos.</p>
<p>The earlier authenticated Advisory navigation review on 27 November is contextual evidence only. It established access to navigation, directory, profiles, booking review and settings for a test account. It did not certify payments, payouts, live video, security, or delivery outcomes, and is not treated as a fresh test of UAT.</p>
<p>Prices are published-page snapshots, in their original currencies and units. Taxes, payment charges, eligibility, geography, promotions and checkout changes may alter the actual amount. Where official pages disagree, the disagreement is retained rather than silently resolved.</p>
'''+table(['Confidence','Examples','How to use it'],[
['High for published terms','GCODE’s advertised 15%; Topmate’s published commission table; Parker Dewey’s stated participant share.','Useful for model comparison; still verify checkout and contracts before acting.'],
['Medium for product positioning','Institutional project workflows, public feature lists and quote-led offers.','Use to shortlist and request a demonstration, not assert audited completeness.'],
['Limited / unresolved','MAARG direct access; GrowthMentor price conflict; undisclosed institutional tariffs.','Do not fill gaps with guessed fees or guaranteed service claims.'],
]))

section('3. What GCODE actually presents today', '''
<p>GCODE positions itself as a network of domain experts, startups/MSMEs, institutions, interns/freshers and enabling partners. The idea is broader than a mentor marketplace: participants can supply expertise, projects, learner capacity, campus access and ecosystem relationships. That is the strategic scope; individual live capabilities require separate evidence.</p>'''+refs('G01','G04','G05')+table(['Capability','Evidence/status','Commercial interpretation'],[
['Five stakeholder audiences','Observed audience pages and homepage.','Segmentation and messaging; not evidence of liquidity in each group.'],
['Advisory directory and bookings','Marketed as live; prior navigation review observed the directory and booking review.','Transactional expert marketplace.'],
['Expert-controlled free/paid services','Explicitly described on Advisory and expert pages.','Free access can acquire users; paid services create transaction revenue.'],
['Scheduling, request response and rescheduling','Public explanation describes slots, a 24-hour response window and rescheduling.','Acceptance rate and time-to-response determine usefulness.'],
['Built-in video room','Claimed: browser room opens before the session; not retested end to end.','Necessary service reliability, not automatically a unique advantage.'],
['Ratings, certification badges, bookmarks','Shown/described in the Advisory explanation, which includes sample UI.','Trust functionality claimed; certification criteria and current live coverage not established.'],
['Advisory platform share','Publicly says GCODE keeps 15% of paid sessions.','Gross platform commission; not contribution margin or net profit.'],
['Expert payout schedule','Publicly describes release one week after a session and Monday payouts to bank/UPI.','A published policy; bank settlement and operational performance not audited.'],
['Events discovery and tickets','Marketed as live; UAT listing shell and filters observed.','Free/paid participation and organiser services are potential channels.'],
['Event wizard, tiers, rounds, scoring, check-in','Described on Events marketing page; sample event data present.','Organiser product claims, not a functional certification.'],
['Institution services','An institution profile offering faculty services is described.','Different from a campus admin console with cohort reporting.'],
['One account across products','Signup says the same login works for Advisory and Events.','Cross-product account continuity claimed, not retested here.'],
['Internships, jobs and projects','Homepage and offering pages explicitly say coming soon.','Roadmap, not current-marketplace traction.'],
['Funding, research and wider partnerships','Benefit statements and partner positioning.','An ecosystem ambition, not a verified transaction product.'],
])+refs('G01','G02','G03','G04','G05','G06')+'''
<div class="note"><strong>Do not mistake illustrations for evidence.</strong> The Advisory page labels its interface as sample data. Example expert ratings, session prices, calendar entries and earnings are not verified customer statistics. The UAT event route rendered no upcoming event cards in the observed snapshot; that says nothing conclusive about the separate live Events site or production event inventory.</div>'''+refs('G02','G07')+'''
<p><strong>Business model established by the available evidence:</strong> a commission marketplace for paid advisory, with free sessions also supported. Events add a second live offering, but a GCODE event take rate, organiser subscription, sponsorship tariff or institutional licence price was not established. Treat those as possible revenue experiments, not existing revenue lines.</p>'''+refs('G03','G05'))

section('4. Competitive landscape and priority', '''
<p>A competitor can resemble GCODE in three different ways: the same user outcome, the same workflow, or the same payer/revenue mechanism. A platform that matches only one may still replace GCODE for a particular customer. Conversely, a long feature list does not make two businesses equivalent.</p>
'''+table(['Category','Priority comparisons','Why it matters'],[
['Broad talent / industry–academia ecosystem','Unstop; Qollabb; Riipen; Practera','Closest structural overlap with the full vision and institutional/project roadmap.'],
['Paid and recurring expert access','Topmate; Clarity; MentorCruise; GrowthMentor','Closest to current Advisory transactions, pricing and repeat usage.'],
['Free/supported mentoring','ADPList; Micromentor; Startup India MAARG','Shows which advice buyers may obtain without a paid marketplace transaction.'],
['Early-career work and learning','Internshala; Parker Dewey; Forage','Differentiate a job listing, paid real project and simulation.'],
['Business execution and ecosystem networks','Flexing It; F6S; TiE','Compete for business problem-solving, trust and founder relationships.'],
['Challenges, events and distribution','Devfolio; Devpost; HackerEarth; Eventbrite','Tests organiser value, sponsor economics and post-event continuation.'],
['Adjacent alternatives','Wellfound; AICTE; GLG','Recruitment access, public internship distribution and enterprise expert trust.'],
])+'''
<p><strong>Immediate monitoring shortlist:</strong> Topmate for advisory acquisition and expert economics; Clarity for business-call positioning; Unstop for events-to-talent conversion; Qollabb for the India project ecosystem; Practera/Riipen for institutional delivery. Add Devfolio when campus hackathons become a principal acquisition channel.</p>
<p>The unspecialised alternative is a trusted local network: an incubator or faculty member introduces an expert, a WhatsApp group distributes an event, a meeting tool hosts a call and an institution handles the project. That assembled workflow is an analyst-identified substitute, not a separately researched vendor. GCODE must justify why a customer should change an existing relationship-based process.</p>''')

profile_html=[]
for group in dict.fromkeys(x['group'] for x in PROFILES):
    profile_html.append('<h3 class="group">'+E(group)+'</h3>')
    for x in [x for x in PROFILES if x['group']==group]:
        assert len(x['codes'])==6
        profile_html.append('<article class="profile"><h3>'+E(x['name'])+'</h3><p class="meta">'+E(x['market'])+' · '+E(x['fit'])+'</p>'+p('<strong>Published offer and model.</strong> '+E(x['facts'])+refs(*x['refs']))+p('<strong>Implication for GCODE — analysis.</strong> '+E(x['lesson']))+p('<strong>Comparison boundary.</strong> '+E(x['boundary']))+'</article>')
section('5. Platform-by-platform assessment',''.join(profile_html))

legend={'C':'Core','S':'Adjacent','U':'Not established','Y':'Simulation'}
matrix=[]
for x in PROFILES:
    matrix.append([E(x['name'])+refs(*x['refs'][:2])]+[f'<span class="code {c}">{legend[c]}</span>' for c in x['codes']])
section('6. Functional overlap matrix', '''
<p><strong>Legend:</strong> Core = central documented offer; Adjacent = related or narrower pathway; Not established = not sufficiently documented in the reviewed sources, <em>not a claim that the feature cannot exist</em>; Simulation = learning exercise, not live-client work. These are analyst focus classifications, not hands-on competitor audit scores.</p>
<p>“Institution tools” means cohort/programme delivery or a substantive institutional workflow, not simply allowing someone with an academic email to create an account. “Projects” means execution of real client work, not merely submitting a competition entry. Challenge platforms therefore receive Adjacent for projects.</p>
'''+table(['Platform','Advice / mentoring','Events / challenges','Real project delivery','Jobs / internships','Institution tools','Founder ecosystem'],matrix,'matrix')+'''
<p><strong>GCODE comparison:</strong> Advisory and Events are the live focus. Real-project delivery and opportunity transactions are roadmap items. Institution service profiles are described, but end-to-end cohort administration was not established. Wider founder/partner relationships are an ecosystem ambition. A future feature should not receive a current-product “Core” rating merely because it appears in benefit copy.</p>'''+refs('G01','G04'))

section('7. Pricing and business-model comparison', '''
<p>A platform can charge the learner, expert, employer, institution, organiser, sponsor or donor. Similar features can therefore support very different economics. Separate the user who participates from the organisation that has a budget and owns the outcome.</p>
'''+table(['Platform / model','Published basis','What cannot be assumed'],[
['GCODE Advisory','15% of paid sessions; free sessions supported.'+refs('G05'),'No complete all-in fee/tax schedule or financial result was audited.'],
['Topmate','10% own-link sales; 20% new marketplace customers. Additional transaction/buyer charges.'+refs('S11','S12'),'Neither percentage is the complete cost of a transaction.'],
['Clarity','15% of collected call fees.'+refs('S17'),'A matching headline percentage does not make service quality or acquisition equal.'],
['MentorCruise','Mentor-priced subscriptions; generally a 20% markup, with minimums/caps and product exceptions.'+refs('S13','S14'),'20% markup is not 20% of the final customer payment.'],
['GrowthMentor','Membership. Live page: $99/month or $891/year; announcement: $600/year.'+refs('S15','S16'),'Conflicting official amounts; confirm checkout before budgeting.'],
['Parker Dewey','Typical project $200–$600; 90% to participant. Free posting; no later-hire conversion fee stated.'+refs('S24'),'These are US-oriented terms, not an India labour or fee template.'],
['Forage','Free to students; company partners pay to host programmes. Free educator access described.'+refs('S25','S26'),'Student participation is not evidence of student subscription revenue.'],
['Practera','Institutional platform licensing and optional shared/managed delivery.'+refs('S09','S10'),'No universal per-student price was verified.'],
['Qollabb','Free entry paths; policy references subscriptions and project/additional-service charges.'+refs('S04','S05','S06'),'Payer-specific rate card and revenue mix remain unverified.'],
['Riipen','Free employer account; institution-facing offer is demo-led.'+refs('S07','S08'),'Do not infer every programme is free, or invent an institutional tariff.'],
['Unstop','Free college/student organiser path described; commercial employer/organiser services.'+refs('S01','S02'),'Current package prices and mentorship commission were not established.'],
['Devfolio / Devpost','Student eligibility can permit free use; commercial campaigns have separate pricing.'+refs('S31','S32','S33','S34'),'Corporate sponsorship campaigns are not the same offer as a qualifying student event.'],
['Eventbrite','Free events: no ticket fees. Paid events: market-specific service/payment charges.'+refs('S37','S38'),'US dollar fees must not be presented as the India rate.'],
['Micromentor / ADPList','Free volunteer guidance pathways documented.'+refs('S18','S20'),'No complete platform revenue mix established; free mentoring is not free implementation.'],
['MAARG / AICTE','Public-programme platforms; AICTE shows free registration.'+refs('S22','S40'),'MAARG fee/eligibility and particular programme terms require confirmation.'],
['F6S / TiE','Free ecosystem entry for F6S; chapter-dependent membership for TiE.'+refs('S28','S29','S30'),'No single comparable global subscription rate or consolidated revenue mix.'],
['Flexing It / GLG / Wellfound','Business/enterprise-facing services; Wellfound also has free job posting.'+refs('S27','S39','S41'),'No single public take rate was verified for those business-service engagements.'],
])+'''
<h3>Why a commission-only comparison is misleading</h3>
<p>On a hypothetical ₹1,000 GCODE session, a 15% share is ₹150 and the remaining ₹850 is before any other costs or contractual adjustments. This does not establish the actual expert settlement. Topmate’s published INR own-link example combines 10% commission with a minimum 2% transaction charge, and separately describes a buyer platform fee. Comparing only “15 versus 10” ignores the acquisition channel and payment charges.</p>'''+refs('G05','S12')+'''
<p>Likewise, an expert who receives $100 while the buyer pays $120 has a 20% markup on the expert amount but a 16.67% platform share of the buyer payment. Minimums and caps can materially change that effective rate. Quote every fee with its denominator and identify whether payment processing is included.</p>'''+refs('S14')+'''
<h3>Most plausible GCODE revenue architecture — hypotheses</h3>
<p><strong>Keep:</strong> transaction revenue on paid advisory, while offering a deliberate free discovery/community layer. <strong>Test next:</strong> paid, scoped programmes sold to institutions or business sponsors, where delivery responsibilities and outcome reporting are explicit. <strong>Later:</strong> recurring access or a campus subscription only after repeat usage and service capacity are proven. <strong>Avoid initially:</strong> charging students merely to see ordinary job listings, or depending on paid listings before a relevant audience exists.</p>
<p>Events can have ticket revenue, sponsorship and managed-event fees, but record each separately. A free event may be an acquisition cost rather than a profit centre. Sponsored student access can be valuable without making the student the payer. Programme delivery and sponsorship are proposals here, not established GCODE revenues.</p>''')

section('8. GCODE business model canvas and payer choices', table(['Component','Current evidence','Decision to make'],[
['Customer segments','Five audiences are publicly described.'+refs('G01'),'Choose a first economic buyer and a narrow urgent problem.'],
['Value proposition','Expert access and community events; wider collaboration promised.','Promise a specific result or useful decision, with clear limits.'],
['Channels','Cross-links between UAT, Advisory and Events.','Measure referrals from experts, institutions and events separately.'],
['Customer relationship','Sessions, requests and events create touchpoints.','Define who owns follow-up and when a second paid outcome should occur.'],
['Revenue','15% share of paid advisory disclosed.'+refs('G05'),'Validate institutional programmes and sponsor budgets through real proposals.'],
['Resources','Product surfaces and public expert/community positioning.','Identify active expertise, accountable delivery staff and real buyer relationships.'],
['Activities','Booking facilitation and events are described.','Include scope design, quality review and support in costed operations.'],
['Partners','Institutions, incubators, associations and ecosystem partners are targeted.','Distinguish an introduction from a partner committed to delivering demand or supply.'],
['Costs','Not supplied.','Measure acquisition, expert coordination, support, payment costs and programme delivery.'],
])+'''
<p><strong>Individual buyer route:</strong> quick to test and close to the live product, but customer value per session may be small and usage episodic. Evaluate repeat bookings and contribution per acquired buyer.</p>
<p><strong>Institution buyer route:</strong> a college pays for a defined cohort experience, employer access, supervised outputs and useful reporting. Potentially recurring, but it adds procurement, academic alignment and delivery work. A free institutional account or an MoU alone is not evidence of a budget.</p>
<p><strong>Business/sponsor buyer route:</strong> a startup, MSME, association or sponsor funds diagnostics, challenge delivery or a supervised problem-solving programme. The buyer must have a real problem, decision owner and acceptable deliverables. Publicity and student participation are not sufficient proof of business value.</p>
<p><strong>Recommended order — analysis:</strong> use live advisory to learn which problems recur; pilot one managed outcome with an institution or business; then expand only where repeat demand and contribution are demonstrable. Avoid launching three separate sales motions before one is repeatable.</p>''')

section('9. Differentiation: promising hypotheses and weak claims', table(['Potential differentiator','Why it might matter','How to prove it','Competitive caveat'],[
['Problem-to-deliverable continuity','Advice becomes a scoped next action, not an isolated conversation.','Track accepted briefs, useful outputs and follow-up purchases.','Qollabb/Practera already support related project workflows.'],
['Sector-specific MSME expertise','A buyer needs the right operational context.','Compare expert match quality and decision usefulness within one sector.','Specialisation must be supported by available experts, not tags alone.'],
['Expert-supervised student teams','Combines practical work with experienced quality review.','Use a rubric, named reviewer and employer acceptance.','Student labour is not automatically cheaper once supervision is costed.'],
['Local institution/business density','A concentrated network may match faster than a broad sparse directory.','Measure active demand and matching time within a city/sector.','MoUs and registrations are weak proxies for active participation.'],
['Verified work records','Outputs and reviews can help employers assess capability.','Obtain permission and record who contributed what.','Certificates alone are easy to reproduce and do not prove performance.'],
['Event-to-follow-up conversion','A good event can establish trust and reveal real demand.','Attribute later sessions/projects to an event cohort.','Devpost/Unstop already connect events with broader outcomes.'],
['Transparent, dependable delivery','Clear responses, settlements and resolution can reduce buyer anxiety.','Track service failures and publish accurate policies.','Operational quality is ongoing work, not a one-time feature.'],
])+'''
<p><strong>Weak differentiation claims:</strong> “one platform for everyone,” “we have AI matching,” “a global community,” “we charge only 15%,” “we have built-in video,” or “we bridge academia and industry.” Each is either broadly represented in this landscape or too general to explain a switching decision. The claim needs a target user, an alternative and evidence of a better result.</p>
<p><strong>Positioning hypothesis:</strong> “GCODE helps [one customer segment] turn [one recurring business problem] into [a specified decision or deliverable], using the right expert and, when useful, a supervised student team.” Replace every bracket with evidence from a pilot. The broader community can remain the distribution network without being the entire first sales pitch.</p>
<p>Do not promise placement, funding, cost savings or expert certification without a defined process and supporting evidence. Competitive websites making large claims do not validate those claims for GCODE.</p>''')

section('10. Capability gaps to validate before expansion', '''
<p>These are gaps in the evidence available to this study, not assertions that the underlying product code lacks every item. They form a product-and-operations checklist for the intended business model.</p>
'''+table(['Priority','Capability / workflow','Evidence needed','Commercial reason'],[
['P0','End-to-end paid session lifecycle','Request → acceptance → payment → meeting → review → settlement → dispute, including failed paths.','A navigation pass does not establish trust in the transaction.'],
['P0','Clear identity and service scope','Expert experience checks, certification criteria and responsibility boundaries.','Prevents overstating expertise and protects repeat trust.'],
['P0','Cross-product customer continuity','Verify account/session behaviour, preferences and event-to-advisory attribution.','A shared-account promise should remove friction in practice.'],
['P0','Accurate public policies and links','Current totals, cancellations, support contacts and policy destinations.','Broken or ambiguous policy paths impair conversion.'],
['P1','Business problem intake','Goal, context, scope, inputs, owner, acceptance criteria and deadlines.','Transforms vague demand into a deliverable a team can price.'],
['P1','Project workspace','Milestones, communications, artefacts, reviewer feedback and change control.','Required for accountable live work, not just listings.'],
['P1','Institution administration','Cohorts, faculty roles, student allocation, rubrics, progress and exportable evidence.','Institutional programme buyers need oversight.'],
['P1','Expert supervision economics','Reviewer time, responsibility, escalation and payment.','Quality costs must appear in programme margins.'],
['P1','Employer usefulness measurement','Acceptance of output, relevant candidates and repeat requests.','Measures business value rather than student activity alone.'],
['P1','Matching quality and responsiveness','Availability, relevant expertise, acceptance and response-time evidence.','A large directory with poor availability is not useful supply.'],
['P2','Programmes and packages','Entitlements, capacity, renewal and pause/refund rules.','Supports recurring revenue only after usage is repeatable.'],
['P2','Partner administration','Programme ownership, qualified demand, referrals and reporting.','Makes a partnership operational rather than purely promotional.'],
['P2','Challenge continuation','Consent-based transition from event output to a scoped pilot.','Helps differentiate from one-off ticketing.'],
])+'''
<p><strong>Release sequencing:</strong> stabilise the current service promise first; pilot a human-supported project workflow next; automate the repeated parts after demand and delivery bottlenecks are known. Use existing scheduling, communication and reporting tools when adequate rather than building an entire campus or recruiting suite before testing its commercial need. This is a scope recommendation, not approval to buy paid software.</p>''')

econ=[]
for price,ops in [(500,25),(1500,40),(5000,100)]:
    revenue=price*.15; processing=price*.02; reserve=price*.02; contribution=revenue-processing-ops-reserve
    econ.append([f'₹{price:,}',f'₹{revenue:,.0f}',f'₹{processing:,.0f}',f'₹{ops:,}',f'₹{reserve:,.0f}',f'₹{contribution:,.0f}',f'{math.ceil(150000/contribution):,}'])
section('11. Illustrative economics and commercial tests', '''
<div class="note"><strong>Scenario, not forecast.</strong> The calculations below are the analyst’s invented operating assumptions to show model sensitivity. They are not GCODE actuals, supplier quotes or industry benchmarks. Only the 15% advertised advisory share is taken from GCODE’s public page.</div>'''+refs('G05')+'''
<p>Assume processing costs equal 2% of session value, a conservative issue/refund reserve equals another 2% of session value, and variable support costs are ₹25/₹40/₹100 respectively. Assume the platform bears these costs. Expert payout is already excluded from the 15% platform revenue. No taxes, discounts, acquisition, fixed staff cost, exceptional losses or financing effects are included in contribution.</p>
'''+table(['Session value','15% platform revenue','Processing assumption','Variable support','Issue reserve','Contribution','Sessions/month to cover ₹150,000 fixed cost'],econ)+'''
<p>At the ₹1,500 illustration, 1,000 paid completed sessions generate ₹15 lakh in session value, ₹2.25 lakh in platform commission and ₹1.25 lakh in contribution before acquisition and fixed costs. With ₹1.5 lakh fixed monthly cost, that is a ₹25,000 shortfall before acquisition. GMV and commission must not be reported as profit.</p>
<p>At ₹125 contribution per paid session, a hypothetical ₹300 customer acquisition cost requires 2.4 sessions to recover, so three comparable completed sessions are needed before fixed overhead. A one-off booking model can therefore struggle even while headline transaction volume rises. Validate real payment and support costs before using this scenario to set prices.</p>
<h3>Programme economics need a different worksheet</h3>
<p>For an institution or sponsor programme, start with contracted programme revenue. Subtract expert/reviewer time, employer sourcing, student support, assessment, software/payment costs, delivery management and acquisition. Count unpaid founder or faculty time at a realistic internal cost. Do not infer a scalable software margin from revenue that requires extensive manual delivery.</p>
<p>A short paid pilot can be valuable even with a modest initial margin if it establishes a credible repeat order. Conversely, a free pilot with impressive registrations but no identifiable budget owner is weak evidence of a viable payer.</p>
<h3>Bottom-up sizing, not a fabricated TAM</h3>
<p>Advisory opportunity = reachable qualified buyers × paid conversion × completed sessions per buyer × average session value × effective platform share. Institution opportunity = reachable budget-owning institutions × paid adoption × annual contracted value. Sponsor opportunity = qualified organisations × accepted programmes × net programme contribution. Use separate denominators; the same event attendee must not be counted again as an unrelated user in every channel.</p>
<p>To estimate a serviceable market, GCODE needs its target geography, sectors, buyer budgets, procurement constraints and active distribution partners. National student or MSME counts alone cannot establish what this product can realistically earn.</p>''')

section('12. Focused launch and distribution strategy', '''
<p><strong>Concentrate the initial network.</strong> Choose one city or accessible institutional cluster, one or two problem categories, and a small set of experts who actually accept work. A plausible first programme could involve two institutions, ten participating businesses and twenty available experts; those are proposed design constraints, not a forecast or a claim about existing partners.</p>
<p><strong>Start with the demand brief.</strong> Interview business owners about the last problem they paid to solve. Ask what they tried, who decided, what it cost, what remained unresolved and which output would have been useful. Avoid asking only whether they like the idea of mentorship or would join a free platform.</p>
<p><strong>Use events as qualified discovery.</strong> Run a problem clinic or sector-specific session with a clear next step. Track which participants later complete a useful consultation or start a paid programme. A large generic cultural audience may be valuable community engagement but should not automatically be credited as an MSME advisory acquisition channel.</p>
<p><strong>Experts are both supply and a channel.</strong> Give them clear positioning, accurate availability and a reason to bring clients onto the platform. Measure self-sourced bookings separately from GCODE-sourced bookings. If the platform claims to deserve a commission for demand generation, it must know which demand it generated.</p>
<p><strong>Institution partnerships need an operator and a buyer.</strong> Identify the programme owner, budget approver, faculty reviewer and employer contact. Agree responsibilities before onboarding a cohort. Curriculum relevance, assessment and student support may matter more than a public directory.</p>
<p><strong>Build a partner scorecard.</strong> Record active problems supplied, qualified experts available, students completing work, accepted business outputs and renewals. A signed MoU, logo or event invitation is a relationship asset, but is not equivalent to revenue or active marketplace supply.</p>
<p><strong>Avoid premature geography expansion.</strong> Remote delivery broadens reach but does not remove buyer-specific context, time zones or support costs. Expand to a second cluster when the first produces repeat purchases and does not depend on ad hoc founder intervention.</p>''')

section('13. Ninety-day validation plan', '''
<p>Targets below are proposed internal experiment gates. They are not external market benchmarks and should be revised against the current baseline. The objective is to discover which model deserves investment, not to maximise registrations.</p>
'''+table(['Period','Work','Evidence / decision gate'],[
['Days 1–15','Select a target sector and payer. Interview 15 businesses, 5 institutions and 10 experts; inspect current usage and costs.','At least three recurring problems with a named decision maker and credible willingness to pay. If absent, narrow or change the segment.'],
['Days 16–30','Offer scoped advisory diagnostics; recruit responsive experts; test the full service lifecycle and attribution.','Record paid conversion, attendance, useful-outcome feedback and actual support minutes. Do not count a free promise as a paid customer.'],
['Days 31–60','Run one paid institution or business-sponsored pilot with explicit outputs and expert review.','Define output acceptance in advance. Suggested gate: ≥70% of completed outputs judged useful by the buyer; investigate every non-useful case.'],
['Days 61–90','Offer a repeat purchase; compare self-sourced vs platform-sourced demand; calculate contribution by cohort.','Suggested gates: ≥30% repeat purchase within a relevant 60-day window; positive variable contribution; at least two independent renewing/paying buyers. Small samples require case-level review.'],
])+'''
<p><strong>Scale if:</strong> more than one customer independently buys the same clearly scoped outcome; delivery is reliable; contribution is positive before discretionary growth spend; and a repeat purchase occurs without exceptional founder effort.</p>
<p><strong>Change the model if:</strong> businesses value implementation but will not pay for calls; institutions want programme management rather than directory access; or event sponsors care about qualified talent rather than ticket sales. Those are distinct products and should be priced and operated explicitly.</p>
<p><strong>Pause a revenue line if:</strong> no budget owner emerges after a bounded test, service failures consume the contribution, or demand consists primarily of unsupported guarantees of jobs/funding. Preserve useful learning without adding permanent product complexity to serve an unproven use case.</p>
<h3>Measure the entire journey</h3>
'''+table(['Journey','Primary measures','Avoid misleading substitutes'],[
['Expert supply','Published-and-available experts; acceptance rate; response time; completed sessions.','Total signed-up expert profiles.'],
['Paid advisory','Buyer conversion; show rate; useful outcome; repeat purchase; contribution.','Bookings requested or payment attempts alone.'],
['Projects','Qualified brief → staffed team → reviewed output → buyer acceptance → repeat.','Certificates issued or hours logged alone.'],
['Institutions','Active cohorts; review load; useful employer outputs; paid renewals.','MoUs signed or students imported.'],
['Events','Attendance; relevant follow-up; subsequent paid outcomes; sponsor renewal.','Registrations or impressions without intent.'],
['Partners','Qualified demand supplied; available expertise; outcomes and renewals.','Partner logos or contact lists.'],
]))

section('14. Risks, trust and operating boundaries', table(['Risk','How it appears','Practical response'],[
['Five-sided cold start','Each group waits for the others to become active.','Launch one problem/payer loop and assemble the necessary supply around it.'],
['Off-platform continuation','Useful first calls move into private messaging and GCODE loses visibility.','Earn continued use through convenience, useful records, support and programme value.'],
['Expert multi-homing','Experts list on several platforms and open few real slots.','Track current availability and responsiveness rather than profile count.'],
['Project quality variability','Students complete tasks but the business cannot use the output.','Scope suitable work, review early and budget expert supervision.'],
['Unclear service promise','A buyer expects implementation from a mentoring session.','Specify advice vs project work vs professional consulting, outputs and limitations.'],
['Unsupported certainty','Marketing implies a certification, placement or funding guarantee.','Publish a clear basis for credentials and distinguish opportunities from outcomes.'],
['Payment and settlement failures','A failed confirmation, cancellation or payout breaks trust.','Test the lifecycle, monitor exceptions and provide a clear resolution owner.'],
['Sensitive information','Client, student or expert material is reused or exposed unintentionally.','Define access, confidentiality and permission for portfolio publication.'],
['Institution delivery overhead','Faculty support, student escalation and sourcing are invisible costs.','Assign ownership and record service time in programme margins.'],
['Volunteer/commercial tension','Experts are unclear when mentoring is donated versus paid.','Make free office hours and paid delivery distinct, with explicit expectations.'],
['Event vanity metrics','Broad event audiences are treated as evidence of advisory demand.','Measure cohort-level conversion to a relevant completed outcome.'],
['Conflicting public descriptions','Checkout, acceptance, payout or policy pages say different things.','Maintain one approved service definition and align the customer-facing journey.'],
])+'''
<p>This is an operating assessment, not a legal or security certification. Before institutional or sensitive professional work, GCODE should establish the appropriate agreements, responsibilities and review process for that work. A competitor’s contractual arrangement is not automatically appropriate for GCODE.</p>
<p>From the earlier 27 November navigation review, unresolved footer destinations and a sign-in close behaviour were observed on Advisory, alongside blocked profile-file requests. Those were not retested in this competitive study. They are conversion/trust follow-ups rather than evidence that the business model cannot work.</p>''')

section('15. Questions management must answer', '''
<ol>
<li>Which product produces paid, completed outcomes today: advisory, events, managed services or another activity? What share repeats?</li>
<li>Who is the first economic buyer, what exact problem do they have, and what alternative do they already use?</li>
<li>How many experts have real available slots and respond to requests? How many profiles are only registrations?</li>
<li>What is the paid-session basket value, true platform share and variable support cost after failed/cancelled cases?</li>
<li>Which of the advertised trust signals are currently operational, and what does “certified” mean?</li>
<li>Does GCODE generate demand, or do experts bring their own buyers? Are those channels tracked separately?</li>
<li>Can a customer move from an event to a session without unnecessary signup or context loss?</li>
<li>Which institutions have an active programme owner and budget, beyond an MoU or an intention to collaborate?</li>
<li>Who owns a live project’s scope, student supervision, expert review, acceptance and dispute resolution?</li>
<li>What work is unsuitable for a student team, and who makes that decision?</li>
<li>What evidence can employers see about individual contributions to team work, with consent?</li>
<li>Which two operating metrics would cause management to stop or redesign an offering?</li>
</ol>
<p>The answers will make the next report more commercially specific than a feature comparison can be. In particular, they determine whether GCODE should primarily be a transactional marketplace, a managed programme provider, an institutional platform or a tightly linked combination.</p>
''')

section('16. Decision and recommended next step', '''
<p><strong>The categories are validated; GCODE’s particular business is not yet validated by this study.</strong> Advisory calls, mentoring subscriptions, student projects, employer-paid learning, institutional delivery and sponsored events all have existing examples. Their coexistence shows that different payers support different outcomes, not that every offering should be combined at launch.</p>
<p><strong>The most defensible near-term experiment is a narrow, measurable service loop.</strong> Start from recurring problems found in current advisory or event audiences; package one useful outcome; assign accountable expert input; and involve student teams/institutions only where the work suits them. Require the buyer to judge usefulness and ask for a repeat order.</p>
<p>Use Unstop to benchmark opportunity and engagement breadth, Qollabb to test the India ecosystem thesis, Practera/Riipen to understand delivery responsibilities, and Topmate/Clarity to benchmark advice transactions. Use free mentoring and opportunity platforms to challenge what GCODE can reasonably charge for.</p>
<p><strong>Management decision:</strong> select one payer, one initial segment and one paid outcome for the next ninety days. Keep the wider ecosystem as a direction, while making the first business promise small enough to deliver and valuable enough to be purchased again.</p>''')

sources_html='<p>All entries were reviewed for this study on 28 November 2026. “Official” means the publisher’s own page; it is not independent validation. Index-only access is noted. UAT browser snapshots are included in the research folder as JSON evidence.</p>'
for key,title,url,note in SOURCES:
    sources_html+=f'<p class="source" id="{key}"><strong>[{key}] {E(title)}</strong><br><a href="{E(url)}">{E(url)}</a><br><span>{E(note)}</span></p>'
section('17. Source register and research limits',sources_html+'''
<p><strong>Excluded from confident conclusions:</strong> unverified revenue, profitability, market share, conversion, funding, exact institutional contract prices and provider claims of superior outcomes. No scraped community totals were turned into audited market-size evidence.</p>
<p><strong>Coverage boundary:</strong> the 24 profiles are the screened comparison set, not every provider considered in search. General tools and informal networks are discussed as assembled substitutes, not presented as separately audited companies. A product or fee can change after the review date.</p>
<p><strong>Files:</strong> gcode-competitive-landscape.pdf is the reading copy; competitor-comparison.csv is the editable comparison; source-register.csv records the evidence URLs; the HTML file is a local/source version and is not intended to render as a webpage inside Google Drive.</p>''')

toc='<ol>'+''.join(f'<li><a href="#{key}">{E(title)}</a></li>' for key,title,_ in sections)+'</ol>'
style='''
@page {size:A4;margin:16mm 13mm 17mm;}
*{box-sizing:border-box}body{font:10.5pt/1.5 Arial,sans-serif;color:#203345;max-width:1080px;margin:36px auto;padding:0 24px;background:white}
h1{font-size:33pt;line-height:1.1;letter-spacing:-1px}h2{font-size:20pt;line-height:1.2;color:#12384d;margin:0 0 18px}h3{font-size:13pt;line-height:1.25;margin-top:24px;break-after:avoid}
p{margin:10px 0}a{color:#176980;text-decoration:none;overflow-wrap:anywhere}.refs{font-size:8pt;color:#567}.cover{min-height:250mm;padding:22mm 0 0}.eyebrow{color:#20758a;font-size:10pt;letter-spacing:2px;font-weight:bold}.subtitle{font-size:17pt;color:#567}.cover-box{border-left:5px solid #18a58e;background:#eaf6f4;padding:18px;margin:28px 0}.cover-meta{margin-top:35px;color:#61717e}.section{break-before:page;margin-top:34px}table{width:100%;border-collapse:collapse;font-size:8.2pt;line-height:1.35;margin:14px 0}thead{display:table-header-group}th{background:#163d51;color:white;text-align:left}td,th{border:1px solid #d1dce3;padding:7px;vertical-align:top;overflow-wrap:anywhere}tr{break-inside:avoid}tbody tr:nth-child(even){background:#f3f7f9}.matrix{font-size:7pt;table-layout:fixed}.matrix th:first-child{width:20%}.matrix td:first-child{font-weight:bold}.code.C{color:#087457;font-weight:bold}.code.S{color:#8b6500}.code.U{color:#788793}.code.Y{color:#7c4790}.callout,.note{padding:15px 18px;border-left:4px solid #15907d;background:#eaf6f4;margin:18px 0}.note{background:#fff6df;border-color:#d29c32}.profile{border-top:1px solid #d1dce3;padding:8px 0 16px;break-inside:avoid}.profile h3{margin-top:10px;font-size:16pt}.meta{font-size:9pt;color:#58717c}.group{margin-top:30px;font-size:17pt;color:#176980}.source{font-size:9pt;break-inside:avoid}.contents{break-before:page}.contents ol{columns:2;column-gap:32px}.contents li{break-inside:avoid;margin:8px 0}li{margin-bottom:8px}.small{font-size:9pt;color:#607080}
@media print{body{max-width:none;margin:0;padding:0}.section{margin-top:0}.cover{height:250mm}.contents ol{columns:1}.profile{break-inside:avoid}a{color:#176980}}
'''
cover='''<div class="cover"><p class="eyebrow">GCODE · BUSINESS & PRODUCT STRATEGY</p><h1>Competitive landscape<br>and business-model assessment</h1><p class="subtitle">Who offers similar scope, functionality and commercial models—and what it means for GCODE.</p><div class="cover-box"><strong>Assessment: substantial overlap exists.</strong><p>24 platform comparisons · 48 primary-source pages · live versus planned scope · monetisation · economics · differentiation · 90-day validation plan</p></div><p class="cover-meta">Prepared for GCODE<br>Reference product: <a href="https://uat.gcode.in/">uat.gcode.in</a><br>Research date: 28 November 2026<br>India-first assessment with global benchmarks</p><p class="small">Public-source research and direct UAT observation. Product claims, analyst interpretation and unvalidated proposals are separated throughout. No claim of an exact competitor census or audited market validation.</p></div>'''
html='<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>GCODE competitive landscape and business-model assessment</title><style>'+style+'</style></head><body>'+cover+'<nav class="contents"><h2>Contents</h2>'+toc+'</nav>'+''.join(f'<section class="section" id="{key}"><h2>{E(title)}</h2>{content}</section>' for key,title,content in sections)+'</body></html>'
(ROOT/'gcode-competitive-landscape.html').write_text(html)
with (ROOT/'competitor-comparison.csv').open('w',newline='') as f:
    w=csv.writer(f, lineterminator="\n");w.writerow(['Platform','Category','Market','Closest overlap','Advice','Events','Real projects','Jobs/internships','Institution tools','Founder ecosystem','Published offer/model','Implication for GCODE (analysis)','Boundary','Sources'])
    for x in PROFILES:w.writerow([x['name'],x['group'],x['market'],x['fit']]+[legend[c] for c in x['codes']]+[x['facts'],x['lesson'],x['boundary'],'; '.join(source_map[i][2] for i in x['refs'])])
with (ROOT/'source-register.csv').open('w',newline='') as f:
    w=csv.writer(f, lineterminator="\n");w.writerow(['ID','Title','URL','Evidence note','Reviewed']);w.writerows([list(s)+['2026-11-28'] for s in SOURCES])
used=set(re.findall(r'\[(G\d+|S\d+)\]',html));assert used <= set(source_map)
words=len(re.findall(r'\b\w+\b',re.sub('<[^>]+>',' ',html)))
(ROOT/'report-metadata.json').write_text(json.dumps({'date':'2026-11-28','platforms':len(PROFILES),'sources':len(SOURCES),'sections':len(sections),'wordCountApprox':words,'economicScenarios':econ},indent=2))
print(json.dumps({'platforms':len(PROFILES),'sources':len(SOURCES),'sections':len(sections),'wordsApprox':words,'html':str(ROOT/'gcode-competitive-landscape.html')}))
