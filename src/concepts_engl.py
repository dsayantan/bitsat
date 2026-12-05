# -*- coding: utf-8 -*-
"""English Proficiency concepts. 10 questions of the 130, and the cheapest marks
on the paper - they take seconds each and need no working."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from concept_kit import C, CH
from doc_lib import dm

CHAPTERS = [

CH("Synonyms, Antonyms & One-word Substitution", [
 C("Read the sentence, not just the word",
   "BITSAT usually gives the word inside a sentence; the context rules out two of the four options before you start.",
   ex=("<i>Forthrightness</i> in speech may not always be a desirable quality. Choose the synonym: "
       "(A) Outspokenness (B) Obliqueness (C) Mendacity (D) Equivocation.",
       "Forthright means direct and frank. Obliqueness and equivocation are the opposite; mendacity is lying.",
       "(A) Outspokenness")),
 C("Use the root, prefix and suffix",
   "<i>in-, un-, dis-, mal-, mis-</i> reverse; <i>bene-, eu-</i> are favourable; <i>-cide</i> kills, <i>-phile</i> loves, <i>-phobia</i> fears.",
   ex=("Choose the antonym of <i>benevolent</i>: (A) Kind (B) Malevolent (C) Generous (D) Compassionate.",
       "<i>bene-</i> means well, <i>male-</i> means ill.",
       "(B) Malevolent")),
 C("One-word substitution",
   "A definition is given and you name it. These repeat year after year - learn the standard list.",
   detail="A few that have appeared: <i>altruism</i> (regard for others as a principle of action), "
          "<i>protocol</i> (code of diplomatic etiquette), <i>dipsomaniac</i> (uncontrollable urge to drink), "
          "<i>kleptomaniac</i> (to steal), <i>pyromaniac</i> (to set fires), <i>megalomaniac</i> (delusions of grandeur).",
   ex=("The person with an uncontrollable urge to consume alcohol is called: "
       "(A) Dipsomaniac (B) Kleptomaniac (C) Megalomaniac (D) Pyromaniac.",
       "<i>dipso-</i> is from the Greek for thirst.",
       "(A) Dipsomaniac")),
 C("Words that look alike",
   "<i>Retribution</i> is punishment, not compensation; <i>sumptuous</i> is lavish, not irritable.",
   detail="Other pairs worth fixing: eminent/imminent, principal/principle, stationary/stationery, "
          "complement/compliment, affect/effect, ingenious/ingenuous.",
   ex=("Choose the antonym of RETRIBUTION: (A) compensation (B) forgiveness (C) contempt (D) grudge.",
       "Retribution is punishment for a wrong; its opposite is pardoning the wrong.",
       "(B) forgiveness")),
 C("Eliminate rather than recognise",
   "If you know two options are wrong, guessing between the other two is worth it: +3 against &minus;1.",
   detail="The expected value of a two-way guess is (3 &minus; 1)/2 = +1 per question. A four-way "
          "blind guess is worth 0, so never guess without eliminating at least one option."),
]),

CH("Grammar & Sentence Correction", [
 C("Subject&ndash;verb agreement",
   "With <i>neither&hellip;nor</i> and <i>either&hellip;or</i>, the verb agrees with the <b>nearer</b> subject.",
   ex=("Find the error: &ldquo;Neither the manager nor the employees / willing to accept / the new terms.&rdquo;",
       "The nearer subject is <i>employees</i>, plural, and the verb is missing altogether.",
       "It should read <i>are willing to accept</i>")),
 C("Tense sequence",
   "After <i>Hardly&hellip;when</i> and <i>No sooner&hellip;than</i>, the first clause is past perfect and the sentence inverts.",
   ex=("Which is correct? (A) Hardly he had entered the room than he was greeted. "
       "(B) Hardly had he entered the room when he was greeted.",
       "<i>Hardly</i> at the front forces the inversion <i>had he</i>, and it pairs with <i>when</i>, not <i>than</i>.",
       "(B)"),
   trap="<i>Hardly&hellip;than</i> and <i>No sooner&hellip;when</i> are both wrong pairings."),
 C("Prepositions after common verbs",
   "<i>Despite</i> takes no <i>of</i>; <i>in spite</i> does take <i>of</i>.",
   ex=("Improve: &ldquo;Despite of being tired, she continued working.&rdquo;",
       "Either drop <i>of</i>, or use <i>in spite of</i>.",
       "Despite being tired, she continued working")),
 C("Each, every, none, one of",
   "<i>Each</i>, <i>every</i> and <i>none</i> take a singular verb; <i>one of the X</i> is followed by a plural noun but a singular verb.",
   ex=("Find the error: &ldquo;Each of the students / have submitted / their assignment.&rdquo;",
       "<i>Each</i> is singular.",
       "<i>has submitted</i>")),
 C("Active and passive voice",
   "The object becomes the subject, the verb takes the right form of <i>be</i> + past participle, and the tense is preserved.",
   ex=("Change to active voice: &ldquo;Then her face was bowed.&rdquo;",
       "The agent is <i>she</i>, and the tense is simple past.",
       "Then she bowed her face")),
 C("Simple, complex and compound",
   "A complex sentence has one main clause and at least one subordinate clause, joined by <i>if, when, because, although, that</i>.",
   ex=("Give the complex form of &ldquo;Spare the rod and spoil the child.&rdquo;",
       "The imperative-and-imperative construction is an implied condition.",
       "If the rod is spared, the child is spoiled")),
 C("Articles",
   "<i>a</i> before a consonant <i>sound</i>, <i>an</i> before a vowel sound - an hour, a university, an MP.",
   detail="It is the sound that decides, not the letter."),
 C("Conditionals",
   "Type 1 real (if + present, will), type 2 unreal present (if + past, would), type 3 unreal past (if + had, would have).",
   detail="<i>If I were</i>, not <i>if I was</i>, in the unreal present."),
]),

CH("Rearrangement & Sentence Improvement", [
 C("Find the opening sentence first",
   "The opener introduces the subject by its full name and contains no pronoun referring backwards.",
   ex=("Arrange: (A) Now under liberalisation&hellip; (B) Banks had to&hellip; (C) Nationalisation set social objectives&hellip; (D) The result&hellip;",
       "C gives the background, B follows from it, A is the contrast, D the consequence.",
       "C &rarr; B &rarr; A &rarr; D")),
 C("Follow the pronouns and the connectives",
   "<i>This, these, it, they, such</i> must point back to something already named; <i>however, but, therefore, hence</i> mark the turn.",
   detail="Look for a mandatory pair - two sentences that must be adjacent - and lock it in before "
          "you consider the rest. That usually eliminates two options at once."),
 C("Chronology and logic",
   "Events go in order; cause precedes effect; the general statement precedes the example.",
   detail="In a PQRS question, decide only the first and last positions if you can - most option sets "
          "differ there."),
 C("Sentence improvement",
   "Choose the shortest option that is grammatical and does not change the meaning.",
   ex=("Improve: &ldquo;She gave a beautiful speech, which everyone enjoyed it.&rdquo;",
       "<i>which</i> already stands for the speech, so <i>it</i> is redundant.",
       "&hellip;which everyone enjoyed"),
   trap="Never pick an option that is grammatical but says something different. Meaning first, brevity second."),
 C("Redundancy",
   "<i>Return back, repeat again, revert back, cope up with, discuss about</i> are all wrong.",
   detail="The prefix or the verb already carries the sense, so the extra word is an error, not a style choice."),
 C("Parallel structure",
   "Items in a list must share a grammatical form: <i>reading, writing and speaking</i>, not <i>reading, writing and to speak</i>."),
 C("Misplaced modifiers",
   "A participial phrase at the front must describe the subject of the main clause.",
   detail="&ldquo;Walking down the road, the tree fell&rdquo; says the tree was walking."),
]),

CH("Reading Comprehension", [
 C("Read the questions first",
   "There are only two or three per passage; knowing them turns reading into searching.",
   detail="BITSAT's passages are short. Do not skim - the questions are usually answerable from "
          "one or two specific sentences."),
 C("Fact against inference",
   "A 'according to the passage' question wants what is stated; an 'it can be inferred' question wants one short step beyond.",
   trap="The commonest wrong answer is true in the world but not supported by the passage. "
        "Everything must be justifiable from the text."),
 C("Beware absolutes",
   "Options containing <i>always, never, all, only</i> are usually wrong, because passages rarely claim that much.",
   ex=("&ldquo;Music is often linked to ______.&rdquo; Options: (A) anger (B) mood (C) anxiety (D) sleep.",
       "The passage speaks of music and emotional state generally; <i>mood</i> is the broad term the text supports.",
       "(B) mood")),
 C("Vocabulary in context",
   "When asked what a word means <i>as used here</i>, substitute each option into the sentence and read it back."),
]),

CH("Idioms & Phrasal Verbs", [
 C("Learn them as whole units",
   "An idiom cannot be worked out from its parts - <i>to throw in the towel</i> has nothing to do with towels.",
   ex=("Choose the meaning of <i>to throw in the towel</i>: (A) to clean up (B) to give up (C) to challenge (D) to celebrate.",
       "From boxing, where a second throws a towel into the ring to concede.",
       "(B) to give up")),
 C("The high-frequency list",
   "A few dozen recur across papers.",
   detail="<i>Call off</i> cancel &middot; <i>put off</i> postpone &middot; <i>carry out</i> execute &middot; "
          "<i>look into</i> investigate &middot; <i>break out</i> begin suddenly &middot; <i>turn down</i> reject &middot; "
          "<i>bring up</i> raise a child or a topic &middot; <i>get over</i> recover from &middot; "
          "<i>a blessing in disguise</i> &middot; <i>once in a blue moon</i> &middot; <i>bite the bullet</i> &middot; "
          "<i>let the cat out of the bag</i> &middot; <i>a retrograde step</i> backwards."),
 C("Particles change everything",
   "<i>Take after</i> resemble, <i>take off</i> remove or depart, <i>take on</i> accept a challenge, <i>take over</i> assume control.",
   detail="The verb tells you almost nothing; the particle carries the meaning."),
]),
]
