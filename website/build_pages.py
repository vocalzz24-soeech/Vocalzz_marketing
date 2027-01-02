#!/usr/bin/env python3
"""Generates the inner pages of vocalzz.com from the content below.

Header, footer and floating buttons are copied from public/index.html so every page matches.
Run after editing:  python3 website/build_pages.py
Clinical text must be approved by Dr. Tanu Garg before publishing. No guarantees, timelines or statistics.
"""
import html
import json
import re
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent / "public"
SITE = "https://vocalzz.com"
WA = "https://wa.me/919910671188"
TEL = "tel:+919910671188"
ADDRESS = "Tower E-004, Logix Blossom County, Sector 137, Noida, Uttar Pradesh 201304"

index = (ROOT / "index.html").read_text(encoding="utf-8")
HEADER = index[index.index('<header class="site-header">'): index.index("</header>") + len("</header>")]
FOOTER = index[index.index('<footer class="site-footer"'): index.index("</body>")]
FOOTER = FOOTER.replace('<script src="/slider.js" defer></script>\n', "")  # the photo slider is only on the home page


def wa(text: str) -> str:
    return f"{WA}?text={quote(text)}"


def esc(s: str) -> str:
    return html.escape(s, quote=True)


def page(path: str, title: str, description: str, crumbs: list[tuple[str, str]], body: str, schema: list[dict], body_class: str = "") -> None:
    url = f"{SITE}{path}"
    crumb_items = [{"@type": "ListItem", "position": i + 1, "name": name, "item": f"{SITE}{href}"}
                   for i, (name, href) in enumerate(crumbs)]
    schema = schema + [{"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": crumb_items}]
    crumb_html = " › ".join(
        f'<a href="{href}">{esc(name)}</a>' if i < len(crumbs) - 1 else f'<span aria-current="page">{esc(name)}</span>'
        for i, (name, href) in enumerate(crumbs))
    doc = f"""<!doctype html>
<html lang="en-IN">
<head>
<!-- Google tag (Google Ads conversion measurement) -->
<script async src="https://www.googletagmanager.com/gtm.js?id=GTM-KSX477XK"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());
</script>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(description)}">
<link rel="canonical" href="{url}">
<link rel="icon" href="/favicon-96.png" type="image/png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta name="theme-color" content="#0B1220">
<meta property="og:type" content="website">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(description)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/photos/clinic.jpg">
<meta property="og:image:alt" content="Vocalzz Speech &amp; Audio clinic, Sector 137, Noida">
<meta name="twitter:card" content="summary_large_image">
<link rel="preload" href="/fonts/fraunces.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/fonts/nunito-sans.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/styles.css">
{"".join(f'<script type="application/ld+json">{json.dumps(s, ensure_ascii=False)}</script>' + chr(10) for s in schema)}</head>
<body{f' class="{body_class}"' if body_class else ""}>

{HEADER}

<main class="wrap">
<nav class="crumbs" aria-label="Breadcrumb">{crumb_html}</nav>
{body}
</main>

{FOOTER}</body>
</html>
"""
    out = ROOT / path.strip("/") / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(doc, encoding="utf-8")


CLINIC = {"@type": "MedicalClinic", "name": "Vocalzz Speech & Audio", "alternateName": "Vocalzz", "url": f"{SITE}/", "telephone": "+91-99106-71188",
          "address": {"@type": "PostalAddress", "streetAddress": "Tower E-004, Logix Blossom County, Sector 137",
                      "addressLocality": "Noida", "addressRegion": "Uttar Pradesh", "postalCode": "201304", "addressCountry": "IN"}}


def aside(service: str, wa_text: str, cb: str = "other") -> str:
    # 10 Dec 2026: call-back first. Desktop visitors (Clarity) read the page, hovered these buttons, but can't easily WhatsApp/call from a laptop.
    return f"""<aside class="aside-card" aria-label="Book an assessment">
<h2>Talk to our team</h2>
<p>Tell us your concern and the age of the person who needs support. We'll suggest a time for an assessment.</p>
<button type="button" class="btn btn-cb" data-cb="{cb}">📞 Request a call back</button>
<a class="btn btn-wa" href="{esc(wa(wa_text))}" target="_blank" rel="noopener">Book on WhatsApp</a>
<a class="btn btn-ghost" href="{TEL}">Call +91 99106 71188</a>
<ul>
<li>Mon–Sat, 10 am to 8 pm · WhatsApp 7 days</li>
<li>Tower E-004, Logix Blossom County, Sector 137, Noida</li>
<li>In-clinic and online sessions</li>
</ul>
</aside>"""


def faq_html(faqs):
    return '<div class="faq" style="margin:12px 0 0">' + "".join(
        f"<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for q, a in faqs) + "</div>"


def faq_schema(faqs):
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}


SERVICES = [
    {
        "slug": "speech-language-therapy", "name": "Speech & Language Therapy", "short": "Speech therapy",
        "title": "Speech Therapy in Sector 137, Noida | Children & Adults | Vocalzz Speech & Audio",
        "desc": "Speech and language therapy in Sector 137, Noida for late talkers, autism, stammering, unclear speech and adults after stroke. Assessment-led, with home practice after every session.",
        "h1": "Speech & Language Therapy in Sector 137, Noida",
        "lead": "Support for children and adults who find it hard to talk, understand, be understood or swallow, led by Dr. Tanu Garg, Speech-Language Therapist with 10+ years' experience.",
        "wa": "Hi Vocalzz, I'd like to know about speech therapy.",
        "who": ["Toddlers who are talking later than expected, or have stopped using words they used to say",
                "Children whose speech is hard for others to understand",
                "Autistic children who need support with communication",
                "Children, teens and adults who stammer",
                "Adults with voice problems, or with speech and language difficulties after a stroke (aphasia)",
                "Children or adults with difficulty chewing or swallowing"],
        "work": ["Understanding and using words, sentences and gestures",
                 "Clear speech sounds (articulation) and speech planning (apraxia)",
                 "Social communication: turn-taking, eye contact, play and conversation",
                 "Fluency: strategies for stammering and confidence when speaking",
                 "Voice care and voice therapy",
                 "Language and communication rehabilitation after stroke"],
        "extra": ("Speech therapy for adults",
                  "Adults can benefit too, for example after a stroke, with a voice problem or with long-standing stammering. Sessions are planned around your goals at work and at home, and can be in the clinic or online. Family members are welcome to join so they know how to help."),
        "faqs": [("At what age should my child start speech therapy?",
                  "There is no fixed age. If you are worried about your child's speech or understanding, an assessment can help at any age. It is often useful to seek advice early rather than wait and see."),
                 ("How long will my child need speech therapy?",
                  "Every child is different, so we don't promise fixed timelines. After the assessment we share realistic goals and review progress with you regularly."),
                 ("Can I practise at home?",
                  "Yes. After every session we show you simple activities to practise at home, because practice between sessions makes a real difference."),
                 ("Do you offer online speech therapy?",
                  "Yes, online sessions are available for families and adults anywhere in India. We'll advise whether online sessions suit your needs.")],
    },
    {
        "slug": "child-not-talking", "name": "Child Not Talking Yet? (Late Talkers)", "short": "Late talkers",
        "title": "Child Not Talking Yet? Speech Therapy for Late Talkers in Noida | Vocalzz Speech & Audio",
        "desc": "Is your 2 or 3 year old not talking yet? Speech therapy for late talkers and speech delay in Sector 137, Noida: assessment, a clear plan and simple activities to practise at home.",
        "h1": "Child Not Talking Yet? Speech Therapy for Late Talkers in Noida",
        "lead": "If your toddler is saying fewer words than other children their age, you're not alone and it's nobody's fault. A speech therapy assessment helps you understand where your child is, and what you can do at home starting this week.",
        "wa": "Hi Vocalzz, my child is not talking yet. Age: ",
        "who": ["Around 18 months: no words yet, or not pointing to show you things",
                "Around 2 years: fewer than about 50 words, or not joining two words (\"more milk\", \"daddy go\")",
                "Around 3 years: speech that family members find hard to understand, or not using short sentences",
                "Any age: stopped using words they used to say, or not responding to their name",
                "Children who understand a lot but don't say much, or who use gestures instead of words"],
        "work": ["Understanding words and simple instructions",
                 "First words, then joining words into short phrases",
                 "Pointing, gestures, eye contact and turn-taking in play",
                 "Clear speech sounds as words grow",
                 "Simple everyday routines you can use at home: meals, bath time, play and reading"],
        "extra": ("Should we wait and see?",
                  "Some children catch up on their own, but many don't, and it's hard to know which group your child is in without an assessment. Getting advice early does no harm: if your child is on track, you'll have peace of mind; if they need support, you start sooner. Every child is different, so we don't promise timelines. After the assessment, we share realistic goals and show you activities to practise at home after every session."),
        "faqs": [("My 2 year old isn't talking. Is that normal?",
                  "Children develop at different speeds, but most 2 year olds use many single words and are starting to join two words. If your child isn't, an assessment helps you understand why and what to do next."),
                 ("Is screen time causing my child's speech delay?",
                  "Too much screen time can mean fewer chances to talk and play together. Reducing it often helps, but speech delay usually has more than one cause, which is why we start with an assessment."),
                 ("Could it be autism?",
                  "Late talking on its own doesn't mean autism. Our team looks at communication, play and social interaction during the assessment, and explains what we see in simple words."),
                 ("How do I book?",
                  "WhatsApp us on +91 99106 71188 with your child's age and your main concern. We reply 7 days a week. Clinic visits are Monday to Saturday, 10 am to 8 pm, at Sector 137, Noida.")],
    },
    {
        "slug": "speech-therapy-adults", "name": "Speech Therapy for Adults", "short": "Adults",
        "title": "Speech Therapy for Adults in Noida | Stammering, Voice, Stroke | Vocalzz Speech & Audio",
        "desc": "Speech therapy for adults in Sector 137, Noida and online: stammering, voice problems, and speech, language or swallowing difficulties after a stroke. Led by Dr. Tanu Garg.",
        "h1": "Speech Therapy for Adults in Noida",
        "lead": "Speech therapy isn't only for children. We help adults who stammer, adults with voice problems, and people with speech, language or swallowing difficulties after a stroke or illness, at our Sector 137 clinic or online.",
        "wa": "Hi Vocalzz, I'd like to know about speech therapy for an adult.",
        # 10 Dec 2026 (Clarity): adult visitors read 20–28 s and left without contacting; many adults who stammer avoid calls
        "wa_label": "💬 WhatsApp us (no call needed)",
        "note": "Prefer not to talk on the phone? Many adults who stammer feel the same. Just send us a WhatsApp message, or leave your number and choose a time that suits you.",
        "who": ["Adults who stammer on the phone, in meetings, in interviews or when introducing themselves",
                "Teachers, singers, call-centre staff and others with a hoarse, tired or weak voice",
                "People who find it hard to speak, find words or understand after a stroke (aphasia)",
                "People with slurred or unclear speech after a stroke or neurological condition",
                "Adults with difficulty chewing or swallowing safely",
                "Family members who want to know how to help a parent at home"],
        "work": ["Stammering: easier speech techniques and real-life practice for calls, meetings and interviews",
                 "Voice: healthy voice use, rest and exercises guided by a therapist",
                 "After a stroke: understanding, word-finding, speaking, reading and writing",
                 "Clearer speech: strength, control and pacing of speech",
                 "Swallowing: safer strategies and exercises, with guidance for family members"],
        "extra": ("Clinic or online",
                  "Many adults prefer online sessions around work, and practising in your own setting is part of the therapy. For swallowing difficulties and for some stroke-related needs, we usually suggest starting at the clinic. Family members are welcome to join so they know how to help. Every person is different, so we start with an assessment and set goals with you."),
        "faqs": [("Is it too late to get help for stammering as an adult?",
                  "No. Many adults start therapy later in life and find practical ways to speak more easily and with more confidence. We don't promise a cure; we focus on what helps you in daily life."),
                 ("How soon after a stroke should speech therapy start?",
                  "Usually as soon as the doctor says it's safe. Starting early can help, but people can still make progress months later. We'll explain what to expect after the assessment."),
                 ("Do you offer online sessions for adults?",
                  "Yes, online sessions are available for adults anywhere in India, for stammering and voice in particular. We'll advise whether online suits your needs."),
                 ("How do I book?",
                  "WhatsApp us on +91 99106 71188 with your main concern. We reply 7 days a week. Clinic visits are Monday to Saturday, 10 am to 8 pm, at Sector 137, Noida.")],
    },
    {
        "slug": "occupational-therapy", "name": "Occupational Therapy", "short": "Occupational therapy",
        "title": "Occupational Therapist in Sector 137, Noida | Children & Adults | Vocalzz Speech & Audio",
        "desc": "Occupational therapy in Sector 137, Noida for children and adults: sensory integration, fine motor skills, handwriting, daily living skills and support after a stroke.",
        "h1": "Occupational Therapist in Noida, Sector 137",
        "lead": "Looking for an occupational therapist near you in Noida? We help children and adults with everyday skills: from holding a pencil and managing busy, noisy places, to getting back to dressing, eating and daily tasks after a stroke.",
        "wa": "Hi Vocalzz, I'd like to know about occupational therapy.",
        "who": ["Children who are very sensitive to noise, touch, clothes or food, or who seek a lot of movement",
                "Children who find buttons, scissors, cutlery or handwriting difficult",
                "Children who find it hard to sit, focus or follow a routine",
                "Children with autism, ADHD or developmental delay who need support with daily activities",
                "Children who seem clumsy or find balance and coordination hard",
                "Adults recovering after a stroke who find dressing, eating, writing or using one hand difficult",
                "Adults and older family members who want to stay as independent as possible with daily tasks at home"],
        "work": ["Sensory integration: helping the body process sensations calmly",
                 "Fine motor skills: grip, hand strength and control",
                 "Handwriting readiness and handwriting",
                 "Attention and organisation for learning",
                 "Daily living skills: dressing, eating and self-care",
                 "After a stroke: hand use, daily routines and independence, working alongside the patient's doctor"],
        "extra": ("Working together with speech therapy and special education",
                  "Many children need more than one kind of support. Our occupational therapists, speech therapist and special educator plan together, so your child works towards one shared set of goals."),
        "faqs": [("What is sensory integration therapy?",
                  "It uses play-based activities to help children respond more comfortably to sights, sounds, touch and movement. Your therapist will explain how it may help your child after the assessment."),
                 ("Is occupational therapy only for children with a diagnosis?",
                  "No. Many children without a diagnosis benefit from support with handwriting, coordination or daily routines."),
                 ("Do you see adults, for example after a stroke?",
                  "Yes. Our occupational therapists work with adults as well as children, including people recovering after a stroke. Every person is different, so we start with an assessment and set goals together with the family."),
                 ("What should my child wear?",
                  "Comfortable clothes they can move and play in.")],
    },
    # Behavioural therapy page closed 21 Dec 2026 (owner: no behaviour therapist; /behavioral-therapy/ redirects to /autism-therapy/).
    {
        "slug": "special-education", "name": "Special Education", "short": "Special education",
        "title": "Special Education & Learning Support in Sector 137, Noida | Vocalzz Speech & Audio",
        "desc": "One-on-one special education in Sector 137, Noida for learning difficulties, dyslexia and academic support, planned alongside speech and occupational therapy.",
        "h1": "Special Education in Sector 137, Noida",
        "lead": "One-on-one support for children who learn differently, so they can build skills and confidence at their own pace.",
        "wa": "Hi Vocalzz, I'd like to know about special education support for my child.",
        "who": ["Children who find reading, spelling or writing much harder than expected (including dyslexia)",
                "Children who find numbers and maths concepts difficult",
                "Children with attention or memory difficulties that affect learning",
                "Children with autism or developmental delay who need adapted teaching",
                "Children who need help keeping up with school work"],
        "work": ["Reading, phonics and spelling",
                 "Writing and expressing ideas",
                 "Early numeracy and maths skills",
                 "Attention, memory and study skills",
                 "Individualised learning goals shared with parents and, where helpful, school"],
        "extra": ("Learning support that fits with therapy",
                  "Our special educator works with our speech and occupational therapists, so learning goals and therapy goals support each other."),
        "faqs": [("Do you assess for dyslexia?",
                  "We assess your child's learning strengths and difficulties and explain what we find. If a formal diagnosis is needed, we'll guide you on next steps."),
                 ("Can you coordinate with my child's school?",
                  "With your permission, we can share strategies that may help at school."),
                 ("How often are sessions?",
                  "We recommend a schedule after the assessment, based on your child's needs.")],
    },
    {
        "slug": "audiology", "name": "Audiology & Hearing Tests", "short": "Audiology",
        "title": "Hearing Test & Audiologist in Sector 137, Noida | Children & Adults | Vocalzz Speech & Audio",
        "desc": "Hearing tests for children and adults and hearing aid consultations in Sector 137, Noida, by an experienced audiologist.",
        "h1": "Audiology & Hearing Tests in Sector 137, Noida",
        "lead": "Hearing checks for every age and hearing aid consultations, with Dr. Tanu Garg, Speech-Language Therapist & Audiologist.",
        "wa": "Hi Vocalzz, I'd like to book a hearing test.",
        "who": ["Children whose speech is delayed, as hearing should be checked when speech is late",
                "Children who don't respond to their name or seem to ignore sounds",
                "Adults and seniors who find conversations, the TV or phone calls hard to follow",
                "Anyone with ringing in the ears or a sudden change in hearing (please see a doctor urgently for sudden hearing loss)",
                "People considering a hearing aid or reviewing their current one"],
        "work": ["Hearing tests for children and adults",
                 "Explaining results in simple words",
                 "Hearing aid consultation and guidance",
                 "Referral to an ENT doctor where needed",
                 "Communication support alongside speech therapy"],
        "extra": ("Hearing and speech, under one roof",
                  "Hearing and speech are closely linked. Because our audiologist is also a speech therapist, a child with late speech can have hearing checked and speech assessed without going to different clinics."),
        "faqs": [("Can young children have a hearing test?",
                  "Yes. Tests are chosen to suit the child's age. Tell us your child's age when booking and we'll explain what to expect."),
                 ("Do you sell hearing aids?",
                  "We offer hearing aid consultations and guidance. Message us to discuss your needs."),
                 ("How long does a hearing test take?",
                  "It depends on the test and the person's age. We'll let you know when you book.")],
    },
    {
        "slug": "voice-therapy", "name": "Voice Therapy", "short": "Voice therapy",
        "title": "Voice Therapy in Sector 137, Noida | Hoarse or Tired Voice | Vocalzz Speech & Audio",
        "desc": "Voice therapy in Sector 137, Noida and online for a hoarse, tired, weak or strained voice. Healthy voice use and guided exercises with Dr. Tanu Garg, Speech-Language Therapist.",
        "h1": "Voice Therapy in Sector 137, Noida",
        "lead": "If your voice often sounds hoarse, gets tired by evening, or feels strained when you talk, voice therapy may help. Sessions are with Dr. Tanu Garg, Speech-Language Therapist with 10+ years' experience, at our Sector 137 clinic or online.",
        "wa": "Hi Vocalzz, I'd like to know about voice therapy.",
        "who": ["Teachers, trainers and lecturers whose voice gets tired or hoarse after classes",
                "Singers, anchors and people who use their voice a lot at work",
                "Call-centre, sales and customer-service staff who talk all day",
                "Anyone whose voice has sounded rough, breathy or weak for a few weeks",
                "People who feel strain, effort or discomfort when speaking",
                "People referred by an ENT doctor for voice therapy"],
        "work": ["How you use your voice day to day, and habits that strain it",
                 "Breathing support for speaking",
                 "Gentle voice exercises, practised step by step",
                 "Voice care: rest, hydration and pacing your voice through the day",
                 "Using your voice in real situations: classes, calls, meetings and presentations"],
        "extra": ("When to see a doctor first",
                  "If your voice has been hoarse for more than 2–3 weeks, or you have pain, difficulty swallowing or breathing, or you cough up blood, please see an ENT doctor first. Voice therapy often works alongside the doctor's advice. Every voice is different, so we start with an assessment and set goals with you."),
        "faqs": [("What is the difference between voice therapy and speech therapy?",
                  "Voice therapy is one part of speech therapy. Speech therapy covers talking, understanding, clear speech, stammering and swallowing; voice therapy focuses on how your voice sounds and feels: loudness, pitch, quality and strain."),
                 ("Can voice therapy be done online?",
                  "Often, yes. Many adults practise well online around work. We'll suggest whether online suits you after the first conversation."),
                 ("How many sessions will I need?",
                  "Every person is different, so we don't promise a fixed number. After the assessment we share realistic goals and review progress with you."),
                 ("How do I book?",
                  "WhatsApp us on +91 99106 71188 with your main concern. We reply 7 days a week. Clinic visits are Monday to Saturday, 10 am to 8 pm, by appointment.")],
    },
    {
        "slug": "therapy-at-home", "name": "Therapy at Home", "short": "Therapy at home",
        "title": "Speech Therapy & Occupational Therapy at Home in Noida | Vocalzz Speech & Audio",
        "desc": "Home sessions of speech therapy and occupational therapy in Noida and Greater Noida by the Vocalzz team. WhatsApp us to check availability in your area.",
        "h1": "Speech & Occupational Therapy at Home in Noida",
        "lead": "When coming to the clinic is hard, our therapists can visit you. Home sessions of speech therapy and occupational therapy in Noida and Greater Noida.",
        "wa": "Hi Vocalzz, I'd like to know about therapy sessions at home.",
        "who": ["Young children who settle better in a familiar place",
                "Families for whom travelling to the clinic regularly is difficult",
                "Adults and seniors recovering after a stroke or illness who find travel tiring",
                "Families who want to see how to build practice into daily routines at home"],
        "work": ["Speech and language: late talking, unclear speech, stammering and communication",
                 "Occupational therapy: fine motor skills, handwriting, attention and daily living skills",
                 "Using your own toys, books and routines, so practice fits real life",
                 "Clear guidance for parents and family on what to practise between sessions"],
        "extra": ("How home sessions work",
                  "Home visits depend on your location and therapist availability. Message us on WhatsApp with your area and the kind of help you're looking for, and we'll tell you what's possible. Every person is different, so we start with an assessment and plan sessions together with you."),
        "faqs": [("Which areas do you visit?",
                  "We visit homes in parts of Noida and Greater Noida, depending on therapist availability. WhatsApp us your sector or society and we'll confirm."),
                 ("Is therapy at home different from therapy at the clinic?",
                  "The goals are the same. At home we use your child's own toys and routines; at the clinic we have the sensory room and more equipment. Many families combine both."),
                 ("How do I book a home session?",
                  "WhatsApp us on +91 99106 71188 with your area, the age of the person and your main concern.")],
    },
    {
        "slug": "stammering-therapy", "name": "Stammering Therapy (हकलाना)", "short": "Stammering",
        "title": "Stammering (हकलाना) Therapy in Noida | Children, Teens & Adults | Vocalzz Speech & Audio",
        "desc": "Stammering (stuttering, हकलाना) therapy in Sector 137, Noida and online, for children, teens and adults. Practical techniques, home practice and support for confidence.",
        "h1": "Stammering (हकलाना) Therapy for Children, Teens and Adults",
        "lead": "Stammering, also called stuttering or हकलाना (haklana), is when the flow of speech gets interrupted: repeating sounds, stretching them, or getting stuck. It is common and it is nobody's fault. With the right support, many people speak more easily and with more confidence. We see children, teens and adults at our Sector 137 clinic and online.",
        "wa": "Hi Vocalzz, I'd like to know about stammering therapy.",
        "who": ["Young children (around 2 to 6 years) who have started repeating sounds or words, or getting stuck",
                "School children who avoid speaking in class or feel teased about their speech",
                "Teens and college students worried about presentations, vivas and interviews",
                "Working adults who stammer on the phone, in meetings or when introducing themselves",
                "Parents who want to know how to respond at home"],
        "work": ["Easier speech techniques, such as gentle starts, light contacts and a comfortable speaking rate, practised step by step",
                 "Ways to move through a moment of stammering with less tension",
                 "Confidence and less avoidance: using the phone, ordering food, answering in class, interviews",
                 "For young children: parent-guided practice at home, with short daily activities",
                 "Practice in real situations through role-play of calls, introductions and presentations"],
        "extra": ("Should we wait, or get an assessment?",
                  "Many young children go through a phase of repeating words while their language grows quickly, and some grow out of it. It's a good idea to get an assessment if the stammering has lasted more than about 6 months, if your child shows tension or struggle, avoids talking or gets upset about it, or if someone in the family stammers. For teens and adults, it is never too late to start."),
        "faqs": [("Can stammering (हकलाना) be cured?",
                  "There is no honest guarantee of a cure. Therapy can help many children and adults speak more easily, stammer with less struggle, and feel more confident speaking in daily life. Young children who get support early often do well. We'll explain what to expect after the assessment."),
                 ("Is online stammering therapy possible?",
                  "Yes. Many teens and adults practise well online, because practising at home or at work is part of the therapy. Children usually need a parent to join the sessions."),
                 ("What should parents do when their child stammers?",
                  "Stay calm and patient, keep eye contact, and let your child finish without completing words for them. Avoid saying \"slow down\" or \"take a breath\". Speaking a little more slowly yourself helps. We'll give you specific home tips after the assessment."),
                 ("How do I book?",
                  "WhatsApp us on +91 99106 71188 with the age of the person and your main concern. We reply 7 days a week. Clinic visits are Monday to Saturday, 10 am to 8 pm, by appointment.")],
    },
    {
        "slug": "speech-therapy-greater-noida", "name": "For Greater Noida Families", "short": "Greater Noida",
        "title": "Speech Therapy for Greater Noida Families | Clinic, Home & Online | Vocalzz Speech & Audio",
        "desc": "Speech therapy, occupational therapy and hearing tests for families in Greater Noida and Greater Noida West: our Sector 137 clinic on the Expressway, home sessions in some areas, or online.",
        "h1": "Speech Therapy for Families in Greater Noida",
        "lead": "We work with families from Greater Noida and Greater Noida West too. Choose what suits you: visits to our Sector 137 clinic on the Noida–Greater Noida Expressway, home sessions in some areas, or online sessions.",
        "wa": "Hi Vocalzz, we live in Greater Noida and I'd like to know about speech therapy.",
        "who": ["Children who are late talkers, have unclear speech, or show signs of autism or speech delay",
                "Children who need help with sensory needs, fine motor skills, handwriting or attention (occupational therapy)",
                "Teens and adults who stammer, and adults with speech or swallowing difficulties after a stroke",
                "Children and adults who need a hearing test or hearing aid advice"],
        "work": ["Clinic visits in Sector 137, Noida: right next to the Noida–Greater Noida Expressway, easy to reach from Greater Noida",
                 "Home sessions of speech therapy and occupational therapy in some parts of Greater Noida, depending on therapist availability",
                 "Online speech therapy sessions from home, with practice activities you can do between sessions",
                 "A mix of the three: for example an assessment at the clinic, then some sessions at home or online"],
        "extra": ("Getting to the clinic from Greater Noida",
                  "Our clinic is at Tower E-004, Logix Blossom County, Sector 137, Noida, next to the Noida–Greater Noida Expressway. Families from Greater Noida usually drive straight up the Expressway; travel time depends on where you start and on traffic, so plan a little extra time for the first visit. Clinic visits are Monday to Saturday, 10 am to 8 pm, by appointment, and we can suggest session times that avoid the busiest hours. Every child is different, so we start with an assessment and then plan sessions with you, at the clinic, at home or online."),
        "faqs": [("Do you visit homes in Greater Noida?",
                  "In some areas, yes, depending on therapist availability. WhatsApp us your sector or society and we'll tell you what's possible."),
                 ("Is online speech therapy useful for my child?",
                  "For many children and adults it works well, especially when a parent joins and practises between sessions. For some needs an in-person assessment comes first. We'll suggest what fits after we understand your concern."),
                 ("How do I book from Greater Noida?",
                  "WhatsApp us on +91 99106 71188 with your area, the age of the person and your main concern. We reply 7 days a week.")],
    },
]

STEPS = """<ol class="steps" style="margin-top:12px">
<li><strong>Assessment</strong><span>We meet you, listen to your concerns and understand strengths and needs.</span></li>
<li><strong>A plan made together</strong><span>Clear goals, shared with you, and coordinated with other therapies if needed.</span></li>
<li><strong>Regular sessions</strong><span>One-on-one, in a group or online, depending on what suits best.</span></li>
<li><strong>Home practice</strong><span>After every session you get simple things to practise at home.</span></li>
<li><strong>Progress reviews</strong><span>We review what's working and adjust the plan.</span></li>
</ol>"""


# "Request a call back" topic pre-picked per page (callback.js); Greater Noida has no button (comparison page, owner 10 Dec 2026).
CB_TOPIC = {"speech-language-therapy": "speech", "child-not-talking": "late_talker", "speech-therapy-adults": "adult", "occupational-therapy": "ot",
            "voice-therapy": "adult", "therapy-at-home": "home", "stammering-therapy": "stammering"}


# Google review quotes approved by the owner on 10 Dec 2026 (shortened with "…" only; no result/timeline or "best" claims, no child names)
GOOGLE_REVIEWS_URL = "https://www.google.com/maps/search/?api=1&amp;query=Vocalzz%20Speech%20and%20Audio%20Sector%20137%20Noida&amp;query_place_id=ChIJz71slSnpDDkRpzljahBPIU0"
REVIEWS = {
    "lalit": ("Lalit S.", "Dr. Tanu explains the therapy process clearly and ensures that we, as parents, understand how to support our child at home… We truly appreciate the team's patience, personal attention, and regular guidance throughout the process."),
    "abuzar": ("Abuzar", "The therapists use different, creative activities according to each child's needs, making every session engaging… We are extremely happy with his progress and highly recommend Vocalzz for Occupational Therapy."),
    "anjali": ("Anjali S.", "Excellent service, excellent staff. Whole team is very knowledgeable."),
    "murtaza": ("Murtaza F.", "The therapists make everything so easy to understand. Super grateful for their help!"),
}


def reviews_html(keys):
    items = "".join(f'<figure class="rv"><blockquote>“{esc(REVIEWS[k][1])}”</blockquote>'
                    f'<figcaption><span class="rv-stars" aria-label="5 out of 5 stars">★★★★★</span> {esc(REVIEWS[k][0])} · Google review</figcaption></figure>'
                    for k in keys)
    return (f'<div class="reviews" aria-label="What families say on Google">{items}'
            f'<a class="rv-all" href="{GOOGLE_REVIEWS_URL}" target="_blank" rel="noopener">Read all 130 reviews on Google →</a></div>')


# 10 Dec 2026: owner's own clinic photos (no people), cleaned and cropped, in public/photos/lp/
CLINIC_PHOTOS = {
    "kids-corner": ("The colourful children's corner at Vocalzz, Sector 137, Noida", "Children's corner 🌈"),
    "therapy-room": ("A therapy room at Vocalzz with soft play mats and child-sized furniture", "Therapy room 🧸"),
    "awards": ("Awards received by Dr. Tanu Garg, including a Speech Excellence Award", "Dr. Tanu's awards 🏆"),
    "clinic-reception": ("The Vocalzz reception area in Logix Blossom County, Sector 137, Noida", "Reception"),
    "waiting-area": ("The Vocalzz waiting area with sofas", "Waiting area 🛋️"),
}
# 22 Dec 2026: the owner's full clinic photo set (53 photos sorted, 31 approved), in public/photos/clinic/.
# No child's face is visible in any of them (owner rule: blur it or don't use the photo).
CLINIC_PHOTOS_NEW = {
    "consultation-room": ("Dr. Tanu Garg's consultation room at Vocalzz, Sector 137, Noida", "Consultation room"),
    "consultation-room-doorway": ("The Vocalzz consultation room seen from the doorway", "Consultation room"),
    "reception": ("Vocalzz reception with the clinic's glass door and awards shelf", "Reception"),
    "kids-corner-wide": ("Children's corner with poufs in the Vocalzz waiting area", "Children's corner 🌈"),
    "ot-room": ("The Vocalzz sensory and occupational therapy room, Sector 137, Noida", "Sensory &amp; OT room"),
    "climbing-wall-gym-balls": ("Climbing wall, gym balls and ramp in the Vocalzz OT room", "Climbing wall"),
    "speech-therapy-room": ("Speech therapy room at Vocalzz with play mats and a child-sized therapy chair", "Speech therapy room"),
    "dr-tanu-awards": ("Awards received by Dr. Tanu Garg, on display at the Vocalzz clinic", "Dr. Tanu's awards 🏆"),
    "cctv-camera": ("A CCTV camera in a Vocalzz therapy room", "CCTV-equipped clinic"),
}
ADULT_SLUGS = {"speech-therapy-adults", "voice-therapy", "audiology"}


def clinic_gallery(names, title="📸 Inside our clinic"):
    def fig(n):
        folder, (alt, cap) = ("clinic", CLINIC_PHOTOS_NEW[n]) if n in CLINIC_PHOTOS_NEW else ("lp", CLINIC_PHOTOS[n])
        return (f'<figure><img src="/photos/{folder}/{n}-1200.webp" srcset="/photos/{folder}/{n}-640.webp 640w, /photos/{folder}/{n}-1200.webp 1200w" '
                f'sizes="(min-width: 800px) 260px, 50vw" width="1200" height="1200" loading="lazy" decoding="async" alt="{esc(alt)}">'
                f'<figcaption>{cap}</figcaption></figure>')
    figs = "".join(fig(n) for n in names)
    return f'<h2>{title}</h2>\n<div class="clinic-photos">{figs}</div>\n'


def build_service(s):
    others = [o for o in SERVICES if o["slug"] != s["slug"]]
    related = "".join(f'<a href="/{o["slug"]}/">{esc(o["name"])}<span>{esc(o["lead"][:80].rsplit(" ", 1)[0])}…</span></a>' for o in others[:3])
    extra_h, extra_p = s["extra"]
    body = f"""<header class="page-hero">
<span class="eyebrow">Our services</span>
<h1>{esc(s["h1"])}</h1>
<p class="lead">{esc(s["lead"])}</p>
<div class="cta-row">
<a class="btn btn-wa" href="{esc(wa(s["wa"]))}" target="_blank" rel="noopener">{esc(s.get("wa_label", "Book an assessment"))}</a>
<a class="btn btn-ghost" href="{TEL}">Call +91 99106 71188</a>
{f'<button type="button" class="btn btn-cb" data-cb="{CB_TOPIC.get(s["slug"], "other")}">📞 Request a call back</button>'}
</div>
{f'<p class="hero-note">{esc(s["note"])}</p>' if s.get("note") else ""}
{"" if s["slug"] == "audiology" else '<p class="fee-line">💰 Consultation ₹399 (fully adjusted if you take a therapy package) · Therapy starting from ₹633 per session</p>'}
<ul class="trust" aria-label="Why families trust us">
<li><span class="star" aria-hidden="true">★</span> 4.9 on Google · 130 reviews</li>
<li>Led by Dr. Tanu Garg · 10+ years</li>
<li>Sector 137, Noida Expressway</li>
<li>WhatsApp us 7 days a week</li>
{"" if s["slug"] == "speech-therapy-greater-noida" else "<li>📹 CCTV-equipped clinic</li>"}
</ul>
{"" if s["slug"] == "speech-therapy-greater-noida" else reviews_html(["abuzar", "anjali"] if s["slug"] == "occupational-therapy" else ["anjali"] if s["slug"] in ADULT_SLUGS else ["lalit", "anjali"])}
</header>
<div class="content">
<article class="prose">
<h2>Who it can help</h2>
<ul>{"".join(f"<li>{esc(x)}</li>" for x in s["who"])}</ul>
<h2>What we work on</h2>
<ul>{"".join(f"<li>{esc(x)}</li>" for x in s["work"])}</ul>
<h2>{esc(extra_h)}</h2>
<p>{esc(extra_p)}</p>
<h2>How it works at Vocalzz</h2>
{STEPS}
<p class="callout">Every person is different, so we don't promise fixed results or timelines. We start with an assessment, set realistic goals with you and review progress regularly.</p>
{"" if s["slug"] == "speech-therapy-greater-noida" else clinic_gallery(["reception", "consultation-room", "dr-tanu-awards"] if s["slug"] in ADULT_SLUGS else ["kids-corner-wide", "speech-therapy-room", "dr-tanu-awards"])}<h2>Frequently asked questions</h2>
{faq_html(s["faqs"])}
<h2>Other services at Vocalzz</h2>
<div class="related">{related}</div>
<p style="margin-top:18px"><a href="/services/">See all services →</a></p>
</article>
{aside(s["name"], s["wa"], CB_TOPIC.get(s["slug"], "other"))}
</div>"""
    schema = [{"@context": "https://schema.org", "@type": "MedicalWebPage", "name": s["h1"], "url": f'{SITE}/{s["slug"]}/',
               "about": {"@type": "MedicalTherapy", "name": s["name"]}, "provider": CLINIC, "inLanguage": "en-IN"},
              faq_schema(s["faqs"])]
    page(f'/{s["slug"]}/', s["title"], s["desc"], [("Home", "/"), ("Services", "/services/"), (s["name"], f'/{s["slug"]}/')], body, schema)


AUTISM_CARD = ('<a class="service-link" href="/autism-therapy/"><strong>Autism Support</strong><span>Speech therapy, occupational therapy and special '
               'education for autistic children, planned together, with guidance for parents.</span><em>Learn more →</em></a>')  # page built by drafts/complete_pages.py


def build_services_index():
    cards = "".join(f"""<a class="service-link" href="/{s['slug']}/"><strong>{esc(s['name'])}</strong><span>{esc(s['lead'])}</span><em>Learn more →</em></a>""" for s in SERVICES)
    cards += AUTISM_CARD
    body = f"""<header class="page-hero">
<span class="eyebrow">Our services</span>
<h1>Therapy services in Sector 137, Noida</h1>
<p class="lead">Every therapy under one roof. Our therapists plan together, and after every session you get guidance on what to practise at home.</p>
</header>
<div class="related services-index" style="margin:12px 0 28px">{cards}</div>
<p class="callout">Not sure which service you need? That's completely normal. Message us with your concern and we'll suggest where to start, usually with an assessment.</p>
<div class="cta-row" style="margin:18px 0 64px">
<a class="btn btn-wa" href="{esc(wa("Hi Vocalzz, I'm not sure which therapy my child needs. Can you help?"))}" target="_blank" rel="noopener">Ask us on WhatsApp</a>
<a class="btn btn-ghost" href="{TEL}">Call +91 99106 71188</a>
<button type="button" class="btn btn-cb" data-cb="other">📞 Request a call back</button>
</div>"""
    schema = [{"@context": "https://schema.org", "@type": "ItemList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "url": f"{SITE}/{s['slug']}/", "name": s["name"]} for i, s in enumerate(SERVICES)]}]
    page("/services/", "Therapy Services in Sector 137, Noida | Vocalzz Speech & Audio",
         "Speech therapy, occupational therapy, special education and audiology in Sector 137, Noida, all under one roof.",
         [("Home", "/"), ("Services", "/services/")], body, schema)


TEAM = [("TG", "Dr. Tanu Garg", "Founder · Speech-Language Therapist & Audiologist",
         "10+ years' experience, previously at Fortis Noida and BL Kapoor Hospital. Leads speech, language and hearing services at Vocalzz.", True),
        ("TK", "Tanishk Kaushik", "Occupational Therapist",
         "Focuses on fine motor skills, handwriting, attention and independence.", False),
        ("MH", "Minhaj Hashmi", "Special Educator & Communication Therapist",
         "Supports learning differences, academics and communication.", False),
        ("JR", "Javed Raza", "", "", False),
        ("MA", "Manu Agrawal", "", "", False),
        ("P", "Parikshit", "", "", False)]


PHOTOS = {"Javed Raza": "javed-raza", "Manu Agrawal": "manu-agrawal", "Parikshit": "parikshit"}


def build_about():
    members = "".join(f"""<article class="member{' lead-member' if lead else ''}"><div class="avatar" aria-hidden="true">{f'<img src="/team/{PHOTOS[name]}.webp" alt="" width="400" height="400" loading="lazy" decoding="async">' if name in PHOTOS else ini}</div>
<h3>{esc(name)}</h3>{f'<div class="role">{esc(role)}</div>' if role else ''}{f'<p>{esc(bio)}</p>' if bio else ''}</article>""" for ini, name, role, bio, lead in TEAM)
    body = f"""<header class="page-hero">
<span class="eyebrow">About us</span>
<h1>About Vocalzz Speech &amp; Audio</h1>
<p class="lead">Vocalzz Speech &amp; Audio is a multi-therapy clinic in Sector 137, Noida for children, adults and seniors, serving Noida families since July 2022. Our promise is simple: <strong>Better Communication, Better Life</strong>.</p>
</header>
<div class="content" style="grid-template-columns:1fr">
<article class="prose">
<figure class="team-photo team-chart" style="margin:0 auto 8px"><img src="/photos/team-chart-1080.webp?v=4" srcset="/photos/team-chart-540.webp?v=4 540w, /photos/team-chart-1080.webp?v=4 1080w" sizes="(min-width: 600px) 520px, 100vw" width="1080" height="1015" loading="lazy" decoding="async" alt="The Vocalzz team: Dr. Tanu Garg, founder, speech therapist and audiologist; Minhaj Hashmi, Tanishk Kaushik, Javed Raza, Manu Agrawal and Parikshit"><figcaption>Our team at Vocalzz, Sector 137, Noida</figcaption></figure>
<h2>Why families choose Vocalzz</h2>
<ul>
<li><strong>Every therapy under one roof:</strong> speech therapy, occupational therapy, special education and audiology.</li>
<li><strong>One team, one plan:</strong> our therapists share notes and agree goals together, so nothing pulls in different directions.</li>
<li><strong>Parents are part of therapy:</strong> after every session you get simple activities to practise at home.</li>
<li><strong>Honest guidance:</strong> every person is different, so we set realistic goals and review progress with you, without promising fixed results or timelines.</li>
<li><strong>Flexible:</strong> one-on-one, group and online sessions, Monday to Saturday, 10 am to 8 pm, by appointment.</li>
</ul>
{clinic_gallery(["consultation-room", "reception", "kids-corner-wide", "speech-therapy-room", "ot-room", "climbing-wall-gym-balls", "consultation-room-doorway", "dr-tanu-awards", "cctv-camera"])}<h2>Visit us</h2>
<p>{esc(ADDRESS)}. <a href="/contact-us/">Directions, hours and contact details →</a></p>
<div class="cta-row" style="margin:18px 0 64px">
<a class="btn btn-wa" href="{esc(wa("Hi Vocalzz, I'd like to book an assessment."))}" target="_blank" rel="noopener">Book an assessment</a>
<a class="btn btn-ghost" href="{TEL}">Call +91 99106 71188</a>
<button type="button" class="btn btn-cb" data-cb="other">📞 Request a call back</button>
</div>
</article>
</div>"""
    schema = [{"@context": "https://schema.org", "@type": "AboutPage", "url": f"{SITE}/about/", "mainEntity": dict(CLINIC, **{
        "@context": "https://schema.org",
        "employee": [dict({"@type": "Person", "name": name}, **({"jobTitle": role} if role else {})) for _, name, role, _, _ in TEAM]})}]
    page("/about/", "About Vocalzz Speech & Audio | Therapy Team in Sector 137, Noida",
         "Meet the Vocalzz team in Sector 137, Noida: speech therapy, audiology, occupational therapy and special education, planned together around each child.",
         [("Home", "/"), ("About us", "/about/")], body, schema)


def build_contact():
    body = f"""<header class="page-hero">
<span class="eyebrow">Contact</span>
<h1>Contact Vocalzz</h1>
<p class="lead">The quickest way to reach us is WhatsApp. You can also call, email or visit the clinic.</p>
</header>
<div class="content">
<article class="prose">
<ul class="info-list contact-light">
<li><span class="ic" aria-hidden="true">📍</span><span><strong>Address</strong><br>Tower E-004, Logix Blossom County,<br>Sector 137, Noida, Uttar Pradesh 201304</span></li>
<li><span class="ic" aria-hidden="true">🕙</span><span><strong>Hours</strong><br>Mon–Sat, 10 am to 8 pm (by appointment)<br>Calls and WhatsApp: 7 days</span></li>
<li><span class="ic" aria-hidden="true">💬</span><span><strong>WhatsApp</strong><br><a href="{WA}" target="_blank" rel="noopener">+91 99106 71188</a></span></li>
<li><span class="ic" aria-hidden="true">📞</span><span><strong>Phone</strong><br><a href="{TEL}">+91 99106 71188</a></span></li>
<li><span class="ic" aria-hidden="true">✉️</span><span><strong>Email</strong><br><a href="mailto:contactus@vocalzz.com">contactus@vocalzz.com</a></span></li>
<li><span class="ic" aria-hidden="true">📸</span><span><strong>Instagram</strong><br><a href="https://www.instagram.com/vocalzz_4u/" target="_blank" rel="noopener">@vocalzz_4u</a></span></li>
</ul>
<div class="cta-row" style="margin-top:18px">
<button type="button" class="btn btn-cb" data-cb="other">📞 Request a call back</button>
<a class="btn btn-ghost" href="https://www.google.com/maps/dir/?api=1&amp;destination=Vocalzz%20Sector%20137%20Noida&amp;destination_place_id=ChIJz71slSnpDDkRpzljahBPIU0" target="_blank" rel="noopener">Get directions</a>
<a class="btn btn-ghost" href="https://www.google.com/maps/search/?api=1&amp;query=Vocalzz%20Speech%20and%20Audio%20Sector%20137%20Noida&amp;query_place_id=ChIJz71slSnpDDkRpzljahBPIU0" target="_blank" rel="noopener">See us on Google Maps</a>
</div>
<div class="map" style="margin-top:20px"><iframe title="Map showing Vocalzz in Sector 137, Noida" loading="lazy" referrerpolicy="no-referrer-when-downgrade"
src="https://maps.google.com/maps?q=Vocalzz%2C%20Tower%20E-004%2C%20Logix%20Blossom%20County%2C%20Sector%20137%2C%20Noida%20201304&amp;z=16&amp;output=embed"></iframe></div>
<h2>Questions about your data</h2>
<p>To see, correct or delete your information, write to <a href="mailto:contactus@vocalzz.com">contactus@vocalzz.com</a> or message us on WhatsApp. Read our <a href="/privacy">privacy notice</a>.</p>
</article>
{aside("assessment", "Hi Vocalzz, I'd like to book an assessment.")}
</div>"""
    schema = [{"@context": "https://schema.org", "@type": "ContactPage", "url": f"{SITE}/contact-us/", "mainEntity": dict(CLINIC, **{
        "@context": "https://schema.org", "email": "contactus@vocalzz.com", "hasMap": "https://maps.google.com/maps?cid=5557810347074861479",
        "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"], "opens": "10:00", "closes": "20:00"}]})}]
    page("/contact-us/", "Contact Vocalzz Speech & Audio | Sector 137, Noida",
         "Contact Vocalzz Speech & Audio, therapy clinic: Tower E-004, Logix Blossom County, Sector 137, Noida 201304. Visits Mon–Sat 10 am to 8 pm; WhatsApp any day. WhatsApp or call +91 99106 71188.",
         [("Home", "/"), ("Contact", "/contact-us/")], body, schema)


def sync_simple_pages():
    """Keep the header and footer of privacy.html and 404.html identical to the homepage."""
    for name in ["privacy.html", "404.html"]:
        f = ROOT / name
        doc = f.read_text(encoding="utf-8")
        doc = re.sub(r'<header class="site-header">.*?</header>', lambda m: HEADER, doc, count=1, flags=re.S)
        doc = re.sub(r'<footer class="site-footer".*?</body>', lambda m: FOOTER + "</body>", doc, count=1, flags=re.S)
        f.write_text(doc, encoding="utf-8")


from blog_posts import POSTS  # noqa: E402

DRAFTS = Path(__file__).resolve().parent / "drafts"
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]


def nice_date(d: str) -> str:
    y, m, day = d.split("-")
    return f"{int(day)} {MONTHS[int(m) - 1]} {y}"


def published_posts():
    return sorted([p for p in POSTS if p["status"] == "published"], key=lambda p: p["date"], reverse=True)


# 10 Dec 2026 (Clarity): blog readers stayed 1–2 min but had no next step until the very end.
# slug: (insert before this h2, question, (link text, url), call-back topic)
BLOG_MID = {
    "late-talker-signs": ("Why hearing should be checked too", "Worried about your child's talking?",
                          ("See how we help late talkers", "/child-not-talking/"), "late_talker"),
    "speech-therapy-mistakes-parents-make": ("6. Talking a lot, and fast", "Is your child talking less than you expected?",
                          ("See how we help late talkers", "/child-not-talking/"), "late_talker"),
    "stammering-tips-teens-adults": ("The habits that quietly make it worse", "Would you like to work on this with a therapist?",
                          ("See our stammering therapy", "/stammering-therapy/"), "stammering"),
    "screen-time-and-speech-delay": ("Simple swaps that help talking", "Worried your child isn't talking much yet?",
                          ("See how we help late talkers", "/child-not-talking/"), "late_talker"),
    "signs-child-needs-occupational-therapy": ("What OT sessions look like", "Noticing a few of these signs?",
                          ("See our occupational therapy", "/occupational-therapy/"), "ot"),
    "online-speech-therapy-stammering-adults": ("Who online therapy suits", "Would you like to try online sessions?",
                          ("See our stammering therapy", "/stammering-therapy/"), "stammering"),
}


# 19 Dec 2026 (owner approved): a short contact box right after each article's opening lines.
# slug: (insert after this many </p>, question, line, call-back topic)
BLOG_TOP = {
    "late-talker-signs": (1, "Worried your child isn't talking yet?", "WhatsApp Dr. Tanu's team and tell us your child's age. Consultation ₹399.", "late_talker"),
    "speech-therapy-mistakes-parents-make": (2, "Worried about your child's speech?", "WhatsApp Dr. Tanu's team and tell us your child's age. Consultation ₹399.", "late_talker"),
    "stammering-tips-teens-adults": (2, "Want to work on your stammer with a therapist?", "WhatsApp us, at our Sector 137 clinic or online. Consultation ₹399.", "stammering"),
    "screen-time-and-speech-delay": (2, "Worried about your child's talking?", "WhatsApp Dr. Tanu's team and tell us your child's age. Consultation ₹399.", "late_talker"),
    "signs-child-needs-occupational-therapy": (2, "Wondering if your child needs OT?", "WhatsApp our team and tell us what you've noticed. Consultation ₹399.", "ot"),
    "online-speech-therapy-stammering-adults": (2, "Want to start stammering therapy online?", "WhatsApp us: sessions in Hindi or English, online or at our Sector 137 clinic. Consultation ₹399.", "stammering"),
}


def top_box(post):
    t = BLOG_TOP.get(post["slug"])
    if not t:
        return post["body"]
    n, q, line, topic = t
    box = (f'<aside class="mid-cta"><p class="mid-q">{esc(q)}</p><p>{esc(line)}</p>'
           f'<div class="cta-row"><a class="btn btn-wa" href="{esc(wa(post["wa"]))}" target="_blank" rel="noopener">💬 WhatsApp us</a>'
           f'<button type="button" class="btn btn-cb" data-cb="{topic}">📞 Request a call back</button></div></aside>\n')
    body, pos = post["body"], 0
    for _ in range(n):
        pos = body.index("</p>", pos) + 4
    return body[:pos] + "\n" + box + body[pos:]


def mid_box(q, link, topic):
    return (f'<aside class="mid-cta"><p class="mid-q">{esc(q)}</p>'
            f'<p>Leave your number and we\'ll call you back, or <a href="{link[1]}">{esc(link[0])} →</a></p>'
            f'<button type="button" class="btn btn-cb" data-cb="{topic}">📞 Request a call back</button></aside>\n')


def build_post(post):
    svc_name, svc_url = post["service"]
    mid = BLOG_MID.get(post["slug"])
    post = dict(post, body=top_box(post))
    if mid and f"<h2>{mid[0]}</h2>" in post["body"]:
        post = dict(post, body=post["body"].replace(f"<h2>{mid[0]}</h2>", mid_box(mid[1], mid[2], mid[3]) + f"<h2>{mid[0]}</h2>", 1))
    if mid:
        svc_name, svc_url = (mid[2][0].replace("See how we help ", "help for ").replace("See our ", ""), mid[2][1]) if post["slug"] != "stammering-tips-teens-adults" else (svc_name, svc_url)
    if post.get("reviewed_on"):
        reviewed = f' · Reviewed by Dr. Tanu Garg, Speech-Language Therapist, on {nice_date(post["reviewed_on"])}'
    elif post["status"] == "published":
        reviewed = " · By the Vocalzz team"
    else:
        reviewed = " · <strong>DRAFT, not yet reviewed</strong>"
    body = f"""<article class="prose article">
<header class="page-hero">
<span class="eyebrow">Parent tips</span>
<h1>{esc(post["title"])}</h1>
<p class="muted">{nice_date(post["date"])}{reviewed}</p>
</header>
{post["body"]}
<p class="callout">This article is general information, not a diagnosis. Every child is different. If you're worried, an assessment is the best way to get advice for your child.</p>
<div class="cta-row" style="margin:18px 0">
<a class="btn btn-wa" href="{esc(wa(post["wa"]))}" target="_blank" rel="noopener">Ask us on WhatsApp</a>
<a class="btn btn-ghost" href="{TEL}">Call +91 99106 71188</a>
<button type="button" class="btn btn-cb" data-cb="{mid[3] if mid else "other"}">📞 Request a call back</button>
</div>
<p>Learn more about <a href="{svc_url}">{esc(svc_name)} at Vocalzz</a> · <a href="/blog/">More parent tips</a></p>
<div style="height:48px"></div>
</article>"""
    schema = [{"@context": "https://schema.org", "@type": "Article", "headline": post["title"], "description": post["description"],
               "datePublished": post["date"], "url": f'{SITE}/blog/{post["slug"]}/', "inLanguage": "en-IN",
               "author": {"@type": "Organization", "name": "Vocalzz Speech & Audio", "url": f"{SITE}/"},
               "publisher": {"@type": "Organization", "name": "Vocalzz Speech & Audio", "url": f"{SITE}/"}}]
    if post.get("reviewed_on"):
        schema[0]["reviewedBy"] = {"@type": "Person", "name": "Dr. Tanu Garg", "jobTitle": "Speech-Language Therapist & Audiologist"}
    path = f'/blog/{post["slug"]}/'
    crumbs = [("Home", "/"), ("Parent tips", "/blog/"), (post["title"], path)]
    if post["status"] == "published":
        page(path, post["seo_title"], post["description"], crumbs, body, schema)
    else:
        global ROOT
        saved, ROOT = ROOT, DRAFTS  # drafts are written outside public/, so they are never served
        try:
            page(path, "[DRAFT] " + post["seo_title"], post["description"], crumbs, body, schema)
        finally:
            ROOT = saved


def update_redirects(has_blog: bool):
    """The old /blog address points to the homepage until the first article is published."""
    f = ROOT / "_redirects"
    lines = [l for l in f.read_text(encoding="utf-8").splitlines() if not l.startswith(("/blog ", "/blog/ ", "# Old blog"))]
    if not has_blog:
        lines += ["# Old blog had no replacement yet: temporary.", "/blog / 302", "/blog/ / 302"]
    f.write_text("\n".join(lines) + "\n", encoding="utf-8")


def build_blog_index():
    posts = published_posts()
    update_redirects(bool(posts))
    if not posts:
        return
    cards = "".join(f"""<a class="service-link" href="/blog/{p['slug']}/"><strong>{esc(p['title'])}</strong><span>{esc(p['summary'])}</span><em>{nice_date(p['date'])} · Read →</em></a>""" for p in posts)
    body = f"""<header class="page-hero">
<span class="eyebrow">Parent tips</span>
<h1>Parent tips from the Vocalzz team</h1>
<p class="lead">Simple, practical guidance on speech, language, learning and development, reviewed by our therapists.</p>
</header>
<div class="related services-index" style="margin:12px 0 24px">{cards}</div>
<aside class="mid-cta" style="margin:0 0 64px"><p class="mid-q">Have a question about your child, or about stammering?</p><p>WhatsApp us 7 days a week, call, or leave your number and we\'ll call you back.</p>
<div class="cta-row"><a class="btn btn-wa" href="{esc(wa("Hi Vocalzz, I read your parent tips and I'd like some advice."))}" target="_blank" rel="noopener">💬 WhatsApp us</a>
<a class="btn btn-ghost" href="{TEL}">Call +91 99106 71188</a>
<button type="button" class="btn btn-cb" data-cb="other">📞 Request a call back</button></div></aside>"""
    page("/blog/", "Parent Tips on Speech & Learning | Vocalzz Speech & Audio",
         "Practical tips for parents on speech delay, stammering, sensory needs and learning, from the Vocalzz therapy team in Sector 137, Noida.",
         [("Home", "/"), ("Parent tips", "/blog/")], body, [])


def _lastmod(u):
    """Date the page's file last changed (IST): today if it has uncommitted edits, else its last git commit.
    Owner, 22 Dec 2026: lastmod helps Google notice updated pages sooner. Returns "" if git isn't available."""
    import datetime
    import os
    import subprocess
    f = ROOT / ("privacy.html" if u == "/privacy" else (u.strip("/") + "/index.html").lstrip("/"))
    env = dict(os.environ, TZ="Asia/Kolkata")
    try:
        if subprocess.run(["git", "status", "--porcelain", "--", str(f)], cwd=ROOT, capture_output=True, text=True, env=env).stdout.strip():
            return (datetime.datetime.utcnow() + datetime.timedelta(hours=5, minutes=30)).strftime("%Y-%m-%d")
        return subprocess.run(["git", "log", "-1", "--format=%cd", "--date=format-local:%Y-%m-%d", "--", str(f)],
                              cwd=ROOT, capture_output=True, text=True, env=env).stdout.strip()
    except OSError:
        return ""


def build_sitemap():
    urls = ["/", "/services/"] + [f"/{s['slug']}/" for s in SERVICES] + ["/autism-therapy/", "/about/", "/contact-us/", "/privacy"]
    if published_posts():
        urls += ["/blog/"] + [f"/blog/{p['slug']}/" for p in published_posts()]

    def entry(u):
        d = _lastmod(u)
        return f"  <url><loc>{SITE}{u}</loc>" + (f"<lastmod>{d}</lastmod>" if d else "") + "</url>\n"
    (ROOT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                                      + "".join(entry(u) for u in urls) + "</urlset>\n", encoding="utf-8")


if __name__ == "__main__":
    for s in SERVICES:
        build_service(s)
    import sys as _sys  # new-design landing pages (drafts/lp_template.py) replace the plain versions at the same URLs
    _sys.path.insert(0, str(Path(__file__).resolve().parent / "drafts"))
    import lp_template
    import complete_pages  # owner, 21 Dec 2026: the 9 "complete" pages (incl. /autism-therapy/) are live; importing it also drops lp_template's draft team/roof blocks
    lp_template.build_live()
    complete_pages.write(ROOT, preview=False)
    import first_screen_b  # owner, 2 Jan 2027: new first screen on the Child Speech + OT pages (live, no test)
    first_screen_b.apply_live(ROOT)
    build_services_index()
    build_about()
    build_contact()
    for post in POSTS:
        build_post(post)
    build_blog_index()
    build_sitemap()
    sync_simple_pages()
    print("Built", len(SERVICES) + 3, "pages,", len(published_posts()), "published articles,",
          len(POSTS) - len(published_posts()), "draft(s) in website/drafts/, and sitemap.xml")
