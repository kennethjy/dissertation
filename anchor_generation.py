from transformers import pipeline

llm = pipeline(
    "text-generation",
    model="deepseek-ai/deepseek-coder-1.3b-instruct",
    device_map="auto",
    dtype="auto",
    max_new_tokens=250,
    temperature=0.4,
)

prompt = '''You will generate two text anchors for a behavioral dimension in delivery work: Reward Preference.
The anchors will define the extremes of an embedding axis for scoring profiles.

---------------------------
DIMENSION DESCRIPTION:
How strongly a delivery driver prefers higher monetary rewards with higher risk versus lower, more stable returns when choosing between tasks

LOW means: Choosing low-effort deliveries with small but predictable outcomes. Avoiding orders with long distances, high complexity, or uncertainty.

HIGH means: Choosing high-effort deliveries that may be long, difficult, or uncertain, in order to maximize earnings.

NOT included: Risk unrelated to rewards, emotions, motivation, personality traits, morality, or social behavior.

Context: App-based delivery drivers selecting delivery orders.
---------------------------

RULES FOR ANCHORS:
1. Produce exactly TWO anchors: LOW_ANCHOR and HIGH_ANCHOR.
2. Each anchor must have EXACTLY 4 sentences.
3. Each sentence should describe one **observable behavior**:
   - Sentence 1: general tendency
   - Sentence 2: decision-making strategy
   - Sentence 3: response to uncertainty, difficulty, or cost
   - Sentence 4: long-term consistency across situations
4. Do NOT reuse key verbs, nouns, or adjectives between LOW and HIGH anchors.
5. Avoid abstract phrases, emotions, motivations, or moral judgments.
6. Stay strictly within the dimension and delivery driver context.
7. Output format:
   LOW_ANCHOR:
   <4 aligned sentences>

   HIGH_ANCHOR:
   <4 aligned sentences>
'''
messages = [
    {"role": "user", "content": prompt},
]
anchors = llm(messages)[0]['generated_text'][1]['content']
print(anchors)

alt_prompt = '''You will generate two text anchors for a behavioral dimension in delivery work: Reward Preference.
The anchors will define the extremes of an embedding axis for scoring profiles.

---------------------------
DIMENSION DESCRIPTION:
This dimension measures how strongly a delivery driver prefers higher monetary rewards versus lower, more stable returns when choosing between tasks of different distance, duration, difficulty, and payment.

LOW means: Choosing low-effort deliveries with small but predictable outcomes. Avoiding orders with long distances, high complexity, or uncertainty.

HIGH means: Choosing high-effort deliveries that may be long, difficult, or uncertain, in order to maximize earnings.

NOT included: Risk unrelated to rewards, emotions, motivation, personality traits, morality, or social behavior.

Context: App-based delivery drivers selecting delivery orders.
---------------------------

RULES FOR ANCHORS:
1. Produce exactly TWO anchors: LOW_ANCHOR and HIGH_ANCHOR.

                vvv CHANGED PART vvv
2. Each anchor should describe the observable behaviors that distinguish LOW and HIGH extremes.
    - Focus only on behaviors that differ between extremes.
    - Use 3–5 sentences; do not include neutral behaviors.
    - Use varied sentence structures and vocabulary; minimize overlap between LOW and HIGH anchors.
    - Only describe directly observable behaviors in the context of delivery driving.
                ^^^ CHANGED PART ^^^
                
3. Do NOT reuse key verbs, nouns, or adjectives between LOW and HIGH anchors.
4. Avoid abstract phrases, emotions, motivations, or moral judgments.
5. Stay strictly within the dimension and delivery driver context.
6. Output format:
   LOW_ANCHOR:
   <4 aligned sentences>

   HIGH_ANCHOR:
   <4 aligned sentences>
'''  # performs worse, edit prompt before trying
