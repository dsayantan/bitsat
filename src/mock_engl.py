# -*- coding: utf-8 -*-
"""English Proficiency for the three mock papers: 10 a paper."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mock_kit import Q

P1 = ("<i>Read the passage and answer the question that follows.</i><br>"
      "&ldquo;Cities draw people because they concentrate opportunity, but the same concentration "
      "that creates work also creates crowding, and crowding is what makes urban air the public "
      "health problem it has become. The remedy most often proposed &mdash; moving industry out of "
      "the centre &mdash; treats the symptom. Traffic, not industry, is now the larger source in "
      "most Indian cities, and traffic follows people.&rdquo;")

P2 = ("<i>Read the passage and answer the question that follows.</i><br>"
      "&ldquo;The first laboratories were kitchens. Early chemists worked with the equipment a cook "
      "would recognise, and their vocabulary still shows it: we distil, we filter, we reduce. What "
      "changed was not the apparatus but the habit of writing down what happened, including the "
      "failures &mdash; which is the whole of the scientific method, and the part hardest to teach.&rdquo;")

P3 = ("<i>Read the passage and answer the question that follows.</i><br>"
      "&ldquo;A language dies roughly every fortnight. The loss is usually described as cultural, "
      "and it is, but it is also a loss of evidence: each language is a record of one way a human "
      "mind can organise experience. When the last speaker of a tongue dies, a natural experiment "
      "that ran for millennia ends without its results ever having been written down.&rdquo;")

T1 = [
Q("Synonyms, Antonyms & One-word Substitution",
  "Choose the word nearest in meaning to the word in italics.<br>"
  "The minister's reply was deliberately <i>ambiguous</i>.",
  "equivocal | forthright | eloquent | concise",
  "Ambiguous means open to more than one reading; equivocal is its close synonym, and "
  "forthright is the opposite.",
  src="2022 Q61, forthrightness in speech"),
Q("Synonyms, Antonyms & One-word Substitution",
  "Choose the word most opposite in meaning to:<br><i>Frugal</i>",
  "extravagant | thrifty | economical | prudent",
  "Frugal means sparing with money; the other three are near synonyms of it.",
  src="2023 Q62, antonym of RETRIBUTION"),
Q("Synonyms, Antonyms & One-word Substitution",
  "One word for &ldquo;a person who believes that human nature is essentially selfish&rdquo;:",
  "cynic | altruist | philanthropist | stoic",
  "A cynic doubts the sincerity of human motives. An altruist and a philanthropist hold the "
  "opposite view.",
  src="2022 Q67, regard for others as a principle of action"),
Q("Synonyms, Antonyms & One-word Substitution",
  "Choose the word nearest in meaning to:<br><i>Lucid</i>",
  "clear | obscure | lavish | fortunate",
  "Lucid means easily understood, from the Latin for light.",
  src="2023 Q63, SUMPTUOUS"),
Q("Synonyms, Antonyms & One-word Substitution",
  "One word for &ldquo;a speech made by a person to himself on the stage&rdquo;:",
  "soliloquy | dialogue | monologue | eulogy",
  "A soliloquy is addressed to no one; a monologue may be addressed to an audience, and a "
  "eulogy is a speech of praise.",
  src="2022 Q68, code of diplomatic etiquette"),
Q("Synonyms, Antonyms & One-word Substitution",
  "A group of fish moving together is called a:",
  "shoal | flock | herd | swarm",
  "Flock is for birds or sheep, herd for cattle, swarm for insects. These collective nouns recur.",
  src="2023 Q?, a group of sheep is known as"),
Q("Grammar & Sentence Correction",
  "Find the part that contains an error.<br>"
  "(a) Each of the candidates / (b) have been informed / (c) about the change in schedule. / "
  "(d) No error",
  "(b) | (a) | (c) | (d)",
  "<i>Each</i> is singular, so the verb must be <i>has been informed</i>.",
  src="2023 Q?, despite being a good teacher"),
Q("Rearrangement & Sentence Improvement",
  "Rearrange to form a coherent paragraph.<br>"
  "P: The result was a steady fall in yields.<br>Q: Farmers began using the same field every "
  "season.<br>R: Nutrients the crop removed were never replaced.<br>"
  "S: Rotation had been abandoned to raise short-term output.",
  "S, Q, R, P | Q, S, P, R | R, P, S, Q | P, R, Q, S",
  "S states the cause, Q the practice that followed, R the mechanism, P the consequence. "
  "Find the sentence that introduces the subject without a backward reference and start there.",
  src="2022 Q69, arrange the sentences to form a coherent paragraph"),
Q("Rearrangement & Sentence Improvement",
  "Improve the underlined part.<br>"
  "She is one of those students <u>who always submits work on time</u>.",
  "who always submit work on time | who always submitting work on time | "
  "whom always submits work on time | which always submits work on time",
  "The relative pronoun refers to <i>students</i>, which is plural, so the verb is plural. "
  "The trap is that <i>one</i> seems to be the subject.",
  src="2025 May 28 Shift 2 Q22, improve the underlined part"),
Q("Reading Comprehension",
  P1 + "<br>According to the passage, the proposal to move industry out of the city centre is:",
  "an incomplete remedy, because traffic is now the larger source | the only workable remedy | "
  "irrelevant, because urban air is not a health problem | effective but too expensive",
  "The passage calls it treating the symptom, and names traffic as the larger source in most "
  "Indian cities. Everything must be justifiable from the text.",
  src="2023 Q?, WHO Global Burden of Disease passage"),
]

T2 = [
Q("Synonyms, Antonyms & One-word Substitution",
  "Choose the word nearest in meaning to:<br><i>Obsolete</i>",
  "outdated | durable | essential | fashionable",
  "Obsolete means no longer in use, having been superseded.",
  src="2023 Q61, fricassee"),
Q("Synonyms, Antonyms & One-word Substitution",
  "Choose the word most opposite in meaning to:<br><i>Candid</i>",
  "evasive | frank | honest | direct",
  "Candid means open and truthful; the other three are synonyms of it, not opposites.",
  src="2025 June 24 Shift 2 Q8, opposite of Candid"),
Q("Synonyms, Antonyms & One-word Substitution",
  "One word for &ldquo;a medicine that relieves pain&rdquo;:",
  "analgesic | antiseptic | antibiotic | antidote",
  "An antiseptic prevents infection, an antibiotic kills bacteria, and an antidote counteracts "
  "a poison.",
  src="2022 Q?, one-word substitution set"),
Q("Synonyms, Antonyms & One-word Substitution",
  "Choose the word nearest in meaning to:<br>"
  "The committee's findings were <i>innocuous</i> and offended nobody.",
  "harmless | inflammatory | ingenious | decisive",
  "In-nocuous is literally &lsquo;not harmful&rsquo;, and the second half of the sentence confirms it.",
  src="2022 Q65, the attack on the freedom of the press"),
Q("Synonyms, Antonyms & One-word Substitution",
  "One word for &ldquo;the practice of having one husband or wife at a time&rdquo;:",
  "monogamy | polygamy | bigamy | celibacy",
  "<i>Mono-</i> gives the count; bigamy is the offence of marrying while already married.",
  src="2022 Q67 set, one-word substitution"),
Q("Synonyms, Antonyms & One-word Substitution",
  "A group of trees growing together is called a:",
  "grove | flock | fleet | bevy",
  "A fleet is of ships, a flock of birds, a bevy of quails. Collective nouns are worth learning "
  "as a list.",
  src="2023 Q?, a group of trees is known as"),
Q("Grammar & Sentence Correction",
  "Find the part that contains an error.<br>"
  "(a) Hardly had he reached the station / (b) than the train / (c) started moving. / (d) No error",
  "(b) | (a) | (c) | (d)",
  "<i>Hardly</i> pairs with <i>when</i>, not with <i>than</i>. <i>No sooner</i> is the one that "
  "takes <i>than</i>.",
  src="2025 May 29 Shift 1 Q19, Hardly had he entered the room"),
Q("Rearrangement & Sentence Improvement",
  "Rearrange to form a coherent sentence.<br>"
  "P: that the experiment could not be repeated<br>Q: the referees pointed out<br>"
  "R: before accepting the paper<br>S: with the apparatus described",
  "Q, R, P, S | R, Q, S, P | P, S, Q, R | S, P, R, Q",
  "Q supplies the subject and verb, R the time clause, then the content clause P with its "
  "qualifier S.",
  src="2025 May 29 Shift 1 Q22, rearrange the parts"),
Q("Rearrangement & Sentence Improvement",
  "Improve the underlined part.<br>"
  "<u>Being a rainy day</u>, the match was called off.",
  "It being a rainy day | Been a rainy day | Having been rainy day | Being rainy day",
  "The participle needs a subject of its own, or it dangles and appears to describe "
  "<i>the match</i>.",
  src="2025 May 28 Shift 1 Q18, Despite of being tired"),
Q("Reading Comprehension",
  P2 + "<br>The passage suggests that the decisive change in early science was:",
  "the habit of recording outcomes, including failures | the invention of new apparatus | "
  "the move out of kitchens into laboratories | the adoption of a specialised vocabulary",
  "The passage says explicitly that what changed was not the apparatus but the habit of writing "
  "down what happened, including the failures.",
  src="2023 Q68, music passage"),
]

T3 = [
Q("Synonyms, Antonyms & One-word Substitution",
  "Choose the word nearest in meaning to:<br><i>Tenacious</i>",
  "persistent | timid | generous | careless",
  "Tenacious means holding firmly, not letting go.",
  src="2023 Q61 set, synonyms"),
Q("Synonyms, Antonyms & One-word Substitution",
  "Choose the word most opposite in meaning to:<br><i>Prodigal</i>",
  "thrifty | wasteful | lavish | extravagant",
  "Prodigal means wastefully extravagant, so the other three restate it rather than opposing it.",
  src="2022 Q66, covert"),
Q("Synonyms, Antonyms & One-word Substitution",
  "One word for &ldquo;something that can be heard&rdquo;:",
  "audible | legible | edible | visible",
  "Legible is read, edible is eaten, visible is seen. The suffix is the same; the root differs.",
  src="2022 Q68 set, one-word substitution"),
Q("Synonyms, Antonyms & One-word Substitution",
  "Choose the word nearest in meaning to:<br>"
  "His <i>meticulous</i> notes made the result easy to reproduce.",
  "scrupulously careful | hastily written | unusually brief | deliberately vague",
  "Meticulous means showing great attention to detail, which is what makes a result reproducible.",
  src="2023 Q64, Rajeev failed in the examination because"),
Q("Synonyms, Antonyms & One-word Substitution",
  "One word for &ldquo;a government by officials&rdquo;:",
  "bureaucracy | aristocracy | democracy | autocracy",
  "The <i>-cracy</i> suffix names the rulers: officials, nobles, the people, one person.",
  src="2022 Q68, code of diplomatic etiquette and precedence"),
Q("Synonyms, Antonyms & One-word Substitution",
  "Choose the meaning of the idiom.<br>He decided to <i>bite the bullet</i> and tell them himself.",
  "to face an unpleasant task with courage | to speak too quickly | to withdraw an accusation | "
  "to take an unnecessary risk",
  "An idiom cannot be worked out from its parts; this one is from the days of surgery without "
  "anaesthetic.",
  src="2025 May 29 Shift 1 Q21, to throw in the towel"),
Q("Grammar & Sentence Correction",
  "Fill in the blank with the correct option.<br>"
  "If I ______ the answer, I would have told you at once.",
  "had known | would know | have known | knew",
  "An unreal past condition takes the past perfect in the <i>if</i> clause and "
  "<i>would have</i> in the main clause.",
  src="2023 Q64, fill in the blank"),
Q("Rearrangement & Sentence Improvement",
  "Rearrange to form a coherent paragraph.<br>"
  "P: but almost none of it reaches the ground as fresh water.<br>"
  "Q: The atmosphere holds an enormous quantity of water.<br>"
  "R: so the total available to a given region changes very little.<br>"
  "S: What falls as rain is balanced by what evaporates,",
  "Q, P, S, R | P, Q, R, S | S, R, Q, P | R, S, P, Q",
  "Q introduces the subject with no backward reference, P supplies the contrast, S the "
  "mechanism and R the consequence. <i>but</i> and <i>so</i> mark the turns.",
  src="2022 Q70, arrange the sentences in a coherent order"),
Q("Rearrangement & Sentence Improvement",
  "Improve the underlined part.<br>"
  "The reason for the delay <u>is because the parts had not arrived</u>.",
  "is that the parts had not arrived | is due to the parts had not arrived | "
  "is because of the parts not arriving | was because the parts had not arrived",
  "<i>The reason &hellip; is because</i> says the same thing twice. The clause after "
  "<i>the reason is</i> must begin with <i>that</i>.",
  src="2025 May 28 Shift 2 Q22, best alternative"),
Q("Reading Comprehension",
  P3 + "<br>The passage describes the death of a language chiefly as:",
  "the loss of evidence about how a mind can organise experience | a purely cultural loss | "
  "an event that happens about once a year | a problem only for linguists",
  "The passage grants the cultural loss and then insists the evidential loss is the one worth "
  "naming. The rate given is roughly once a fortnight.",
  src="2023 Q69, how is music an important part of life"),
]

TESTS = [T1, T2, T3]
