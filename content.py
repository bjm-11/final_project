
# content.py

WORDS = {
    "초등학교": [
        ("country", "나라"),
        ("shy", "수줍은"),
        ("meet", "만나다"),
        ("shake", "흔들다"),
        ("hand", "손"),
        ("bow", "인사하다, 절하다"),
        ("greet", "인사하다"),
        ("surprised", "놀란"),
        ("gently", "부드럽게"),
        ("touch", "만지다, 닿다"),
        ("respect", "존중"),
        ("together", "함께"),
        ("interesting", "흥미로운"),
        ("smile", "미소 짓다"),
        ("different", "다른"),
    ],
    "중학교": [
        ("international", "국제적인"),
        ("excited", "신이 난"),
        ("nervous", "긴장한"),
        ("different", "다른"),
        ("handshake", "악수"),
        ("extend", "뻗다, 내밀다"),
        ("recognize", "알아보다, 인식하다"),
        ("common", "흔한, 일반적인"),
        ("greeting", "인사"),
        ("permission", "허락"),
        ("tradition", "전통"),
        ("generation", "세대"),
        ("connection", "연결, 유대"),
        ("welcome", "환영하다"),
        ("reflect", "반영하다"),
    ],
    "고등학교": [
        ("various", "다양한"),
        ("participant", "참가자"),
        ("cultural", "문화적인"),
        ("background", "배경"),
        ("communicate", "의사소통하다"),
        ("comfortably", "편안하게"),
        ("custom", "관습"),
        ("encounter", "마주치다"),
        ("gesture", "몸짓, 제스처"),
        ("traditional", "전통적인"),
        ("symbolize", "상징하다"),
        ("unity", "통일, 화합"),
        ("belonging", "소속감"),
        ("underlying", "내재된, 근본적인"),
        ("awareness", "인식, 이해"),
        ("familiarity", "친숙함"),
        ("reflect", "반영하다"),
        ("establish", "형성하다, 확립하다"),
        ("appreciate", "이해하고 가치를 인정하다"),
        ("community", "공동체"),
    ],
}


READINGS = {
    "초등학교": """초등학교 버전 (Elementary School)

Scene 1. 캠프 첫날
Today is the first day of the Youth Camp. Children from many countries are here. Hajun is from Korea. He is very happy but a little shy.
“Wow! So many new friends!” he says.

Scene 2. 미국: 악수
A boy comes to Hajun.
“Hello! My name is Ethan. I’m from the USA.”
“Nice to meet you!” says Hajun.
Ethan gives his hand to Hajun. Hajun bows.
Ethan says, “In the USA, we shake hands.”
“Oh! I see!” says Hajun. He shakes Ethan’s hand.

Scene 3. 프랑스: 볼 인사
Next, Hajun meets a girl from France.
“Hi! I’m Chloé.”
Hajun holds out his hand. But Chloé gives him a cheek greeting. She touches her cheek to his cheek.
Hajun is surprised.
Chloé says, “It’s okay! In France, friends greet each other like this. It’s called la bise.”
“Oh, really?” says Hajun.

Scene 4. 뉴질랜드: 홍이
Then, a girl comes to Hajun.
“Kia ora! I’m Aroha. I’m from New Zealand.”
“What does Kia ora mean?” asks Hajun.
“It means hello! Let’s try the hongi.”
Aroha gently touches her nose and forehead to Hajun’s.
“This is the hongi. It is a special Māori greeting.”
“Wow! That’s interesting!” says Hajun.

Scene 5. 태국: 와이
Last, Hajun meets Ploy from Thailand.
“Hello! I’m Ploy.”
Ploy puts her hands together and bows.
“This is the wai. It shows respect.”
Hajun does the same.
“Sawasdee!” he says.
Ploy smiles.

Scene 6. 캠프파이어
At night, the friends sit around a campfire.
“Hajun, how do you say hello in Korea?” asks Ethan.
Hajun stands up and bows.
“We say ‘Annyeonghaseyo.’ We bow when we greet people.”
“Let’s try it!” says Chloé.
Everyone bows together.
They laugh and have a good time.
Hajun thinks, “We say hello in different ways, but we can all smile!”""",

    "중학교": """Hello Around the World

Scene 1. 캠프 첫날
Today is the first day of the international Youth Camp. Kids from many countries are here. Hajun is from Korea. He is excited, but he is a little nervous, too.
He has never met so many people from different countries before.
“So many new friends!” he says.

Scene 2. 미국: 악수 (Handshake)
A tall boy walks to Hajun.
“Hi, I’m Ethan. I’m from the USA. Nice to meet you.”
Ethan holds out his hand. But Hajun bows. Ethan smiles.
“In the USA, we shake hands. A handshake is often used when people meet for the first time.”
“Oh, I see!” Hajun shakes Ethan’s hand.
“Now I have learned a new way to say hello!” Hajun says.

Scene 3. 프랑스: 볼 인사 (La Bise)
Next, Hajun meets Chloé from France. This time, Hajun holds out his hand. But Chloé leans in and touches her cheek to his cheek, one side and then the other.
Hajun’s face turns red.
Chloé smiles. “Don’t worry! In France, some friends greet each other like this. This greeting is called la bise.”
“Have you ever tried this greeting before?” Chloé asks.
“No, I haven’t. This is my first time!” Hajun answers.

Scene 4. 뉴질랜드: 홍이 (Hongi)
Then a girl from New Zealand comes over.
“Kia ora! I’m Aroha. I’m Māori.”
“Kia ora? What does that mean?” Hajun asks.
“It means hello. Let me show you the hongi.”
Aroha explains that the hongi has been a Māori tradition for many generations.
With Hajun’s permission, Aroha gently presses her nose and forehead to Hajun’s.
“We share our breath. The hongi is used to welcome people and show a connection between them.”

Scene 5. 태국: 와이 (Wai)
Last, Hajun meets Ploy from Thailand. Ploy puts her hands together and bows a little.
“Sawasdee! This greeting is called the wai. It shows respect.”
“The wai is used to greet people and show respect in Thailand,” Ploy explains.
Hajun puts his hands together, too.
“Sawasdee! I have just learned another way to say hello!”

Scene 6. 캠프파이어 (Campfire)
That night, the friends sit around the campfire.
“Hajun, how do you say hello in Korea?” Ethan asks.
Hajun stands up and bows.
“We say ‘Annyeonghaseyo.’ In Korea, we bow. Bowing is often used to show respect, too.”
“Let’s try it!” says Chloé.
Everyone bows together and laughs.
“I have already learned four new ways to say hello today,” Hajun says happily.
Hajun thinks, “Hello is different everywhere, but a smile is the same.”""",

    "고등학교": """High School Version
Greetings Around the World: More Than Just Words

Scene 1. 캠프 첫날
The International Youth Camp brought together teenagers from various parts of the world to exchange cultural experiences and develop friendships. Among the participants was Hajun, a student from South Korea, who was both excited and nervous about meeting people from different cultural backgrounds.
As he looked around the crowded campsite, he wondered what he would discover during the program. Although he had studied English for years, he was unsure whether he would be able to communicate comfortably with people whose customs were different from his own.

Scene 2. 미국: 악수
While exploring the campsite, Hajun was approached by Ethan, a boy from the United States. With a friendly smile, Ethan introduced himself and extended his hand. Not knowing what to do, Hajun politely bowed instead.
Ethan quickly recognized the cultural difference and explained that shaking hands was a common way of greeting someone in the United States, particularly when meeting for the first time. Hajun then shook his hand and thanked him for the explanation.
This experience made Hajun realize that even an ordinary gesture, such as extending one's hand, could carry different meanings depending on the culture.

Scene 3. 프랑스: 볼 인사
Later, Hajun encountered Chloé, a girl from France. Having learned from his previous experience, he immediately offered his hand. However, Chloé greeted him by gently touching her cheek to his, repeating the gesture on the opposite side.
Taken by surprise, Hajun stepped back slightly. Chloé noticed his reaction and explained that the greeting was known as la bise, a traditional cheek greeting commonly exchanged among friends and family in France.
She also pointed out that the number of cheek touches and the way the greeting was performed could differ according to the region and the relationship between the people involved.
Hajun began to understand that greetings were not merely physical gestures but also reflected the degree of familiarity and social relationships between individuals.

Scene 4. 뉴질랜드: 홍이
As Hajun continued exploring the camp, he met Aroha, a girl from New Zealand who introduced herself as Māori. She greeted him with the expression "Kia ora," which is commonly used to mean hello in Māori.
Curious about the unfamiliar expression, Hajun asked her about its meaning. Aroha then introduced him to the hongi, a traditional Māori greeting in which two people gently press their noses and foreheads together.
According to Aroha, the hongi symbolizes the sharing of breath and represents a deep connection between individuals. Through this greeting, people express a sense of unity and belonging that goes beyond spoken language.
Fascinated by its symbolic meaning, Hajun realized that a greeting could communicate cultural values that words alone might not fully express.

Scene 5. 태국: 와이
Towards the end of the afternoon, Hajun met Ploy, a girl from Thailand. Instead of extending her hand, she placed her palms together in front of her chest and slightly lowered her head. She explained that this traditional gesture was called the wai.
The wai is widely used in Thailand to greet others and show respect. However, the way it is performed varies depending on factors such as age and social status. In general, the gesture reflects the importance of respect and social relationships in Thai culture.
After listening to her explanation, Hajun carefully imitated the gesture. He was beginning to recognize that understanding a foreign greeting required more than memorizing its name or learning how to perform it. It also required an awareness of the cultural values underlying the gesture.

Scene 6. 캠프파이어
That evening, the campers gathered around a campfire and shared stories about their countries. When Ethan asked how people greeted one another in Korea, Hajun demonstrated a polite bow and introduced the expression "Annyeonghaseyo."
He explained that bowing was commonly used in Korea to express respect, particularly when greeting older people or those in higher social positions. Interested in the custom, the other campers decided to try it themselves.
As everyone exchanged greetings and imitated one another's gestures, the campsite was filled with laughter. Looking at his new friends, Hajun reflected on what he had learned throughout the day.
Although greetings differ from culture to culture, they share a common purpose: establishing connections between people. Whether expressed through a handshake, a cheek greeting, or a bow, these gestures reveal the values and traditions of the communities to which people belong.
Hajun finally understood that cultural understanding begins when people become willing to look beyond unfamiliar behaviors and appreciate the meanings behind them."""
}


GRAMMAR = {
    "초등학교": {
        "문법 1. 3인칭 단수": {
            "설명": """
주어가 he, she, it 또는 한 사람·하나의 사물일 때 현재시제 동사에 -(e)s를 붙입니다.

- I meet my friend.
- He meets his friend.
- She smiles.
- Hajun bows.

**기본 규칙**
- 대부분의 동사: -s (meet → meets)
- -sh, -ch, -s, -x, -o로 끝나는 동사: -es (go → goes)
- 자음 + y: y를 i로 바꾸고 -es (study → studies)
""",
            "문제": [
                ("Hajun _____ from Korea.", ["am", "is", "are", "be"], "is",
                 "Hajun은 3인칭 단수이므로 is를 사용합니다."),
                ("She _____ at her friend.", ["smile", "smiles", "smiling", "smiled"], "smiles",
                 "She는 3인칭 단수이므로 smiles가 됩니다."),
                ("He _____ his friends.", ["meet", "meets", "meeting", "met"], "meets",
                 "meet에 -s를 붙여 meets를 사용합니다."),
                ("Ploy _____ her hands together.", ["put", "puts", "putting", "are put"], "puts",
                 "Ploy는 한 사람이므로 puts를 사용합니다."),
            ],
        },
        "문법 2. 의문문 (What / How)": {
            "설명": """
**What**은 '무엇'이라는 의미로 사물이나 내용에 대해 질문할 때 사용합니다.

- What does Kia ora mean?
- What is your name?

**How**는 '어떻게'라는 의미로 방법이나 상태를 질문할 때 사용합니다.

- How do you say hello in Korea?
- How are you?

**기본 구조**
- What + do/does + 주어 + 동사원형?
- How + do/does + 주어 + 동사원형?
""",
            "문제": [
                ("_____ does Kia ora mean?", ["What", "How", "Who", "Where"], "What",
                 "Kia ora의 의미를 묻고 있으므로 What을 사용합니다."),
                ("_____ do you say hello in Korea?", ["What", "How", "Who", "When"], "How",
                 "인사하는 방법을 묻고 있으므로 How를 사용합니다."),
                ("What _____ your name?", ["am", "are", "is", "do"], "is",
                 "What is your name?은 이름을 묻는 표현입니다."),
                ("How _____ Hajun feel?", ["do", "does", "is", "are"], "does",
                 "Hajun은 3인칭 단수이므로 does를 사용합니다."),
            ],
        },
    },

    "중학교": {
        "문법 1. 현재완료": {
            "설명": """
현재완료는 **have/has + 과거분사(p.p.)** 형태입니다.

과거에 시작된 일이나 경험이 현재와 관련되어 있을 때 사용합니다.

**대표적인 용법**
1. 경험: ~해 본 적이 있다.
   - I have met many people.
   - Have you ever tried this greeting?

2. 완료: ~했다.
   - I have just learned a new expression.

3. 계속: 쭉 ~해 왔다.
   - She has lived here for years.

4. 결과: ~해 버렸다.
   - He has lost his key.

**주요 표현**
- ever: 지금까지, 한 번이라도
- never: 한 번도 ~않다
- just: 막, 방금
- already: 이미
- for: ~동안
- since: ~이래로
""",
            "문제": [
                ("I _____ never met so many people before.", ["has", "have", "am", "was"], "have",
                 "주어 I에는 have를 사용합니다."),
                ("Have you ever _____ this greeting?", ["try", "tried", "trying", "tries"], "tried",
                 "현재완료는 have + 과거분사 형태입니다."),
                ("She has _____ learned a new greeting.", ["just", "yesterday", "ago", "last"], "just",
                 "just는 현재완료와 함께 막 ~했다는 의미를 나타냅니다."),
                ("He _____ lived here for ten years.", ["have", "has", "is", "does"], "has",
                 "He는 3인칭 단수이므로 has를 사용합니다."),
            ],
        },
        "문법 2. 수동태": {
            "설명": """
수동태는 동작을 받는 대상이 주어가 되는 표현입니다.

**기본 구조**
- 주어 + be동사 + 과거분사(p.p.)

능동태:
- People use a handshake.

수동태:
- A handshake is used.

**시제에 따른 수동태**
- 현재: am/is/are + p.p.
- 과거: was/were + p.p.
- 현재완료: have/has been + p.p.

지문 속 예문:
- A handshake is often used when people meet for the first time.
- The hongi is used to welcome people.
- This greeting is called la bise.
""",
            "문제": [
                ("A handshake _____ often used.", ["is", "are", "has", "do"], "is",
                 "A handshake는 단수이므로 is used를 사용합니다."),
                ("The hongi _____ used to welcome people.", ["is", "are", "does", "have"], "is",
                 "수동태의 기본 형태는 be동사 + 과거분사입니다."),
                ("This greeting _____ called la bise.", ["is", "does", "has", "have"], "is",
                 "This greeting은 단수이므로 is called가 됩니다."),
                ("English _____ spoken in many countries.", ["is", "are", "have", "do"], "is",
                 "English는 단수 취급하므로 is spoken을 사용합니다."),
            ],
        },
    },

    "고등학교": {
        "문법 1. 관계대명사": {
            "설명": """
관계대명사는 앞에 나온 명사를 수식하는 절을 연결합니다.

**주요 관계대명사**
- who: 사람을 선행사로 하며 주어 역할
- whom: 사람을 선행사로 하며 목적어 역할
- which: 사물이나 동물을 선행사로 함
- that: 사람과 사물 모두에 사용 가능

**예문**
- Ethan is a boy who lives in the United States.
- This is a greeting which shows respect.
- She met a girl who was from France.

**관계대명사 that**
- 제한적 용법에서 사람과 사물 모두에 사용할 수 있습니다.
""",
            "문제": [
                ("Ethan is a boy _____ lives in the USA.", ["who", "which", "where", "when"], "who",
                 "선행사가 사람이고 관계대명사가 주어 역할을 하므로 who가 적절합니다."),
                ("This is a greeting _____ shows respect.", ["who", "which", "whom", "whose"], "which",
                 "선행사가 사물이므로 which를 사용합니다."),
                ("She met a girl _____ speaks Māori.", ["which", "who", "where", "when"], "who",
                 "선행사가 사람인 a girl이므로 who를 사용합니다."),
                ("The custom _____ I learned was interesting.", ["who", "which", "where", "when"], "which",
                 "선행사가 사물인 the custom이고 목적어 역할을 하므로 which가 적절합니다."),
            ],
        },
        "문법 2. 분사구문": {
            "설명": """
분사구문은 부사절을 간결하게 줄여 표현하는 방법입니다.

**기본 원리**
1. 부사절과 주절의 주어가 같을 때 부사절의 주어를 생략합니다.
2. 접속사를 생략할 수 있습니다.
3. 동사를 현재분사(-ing) 또는 과거분사(p.p.)로 바꿉니다.

**능동 관계**
- When he explored the campsite, he met Ethan.
- Exploring the campsite, he met Ethan.

**수동 관계**
- Because he was taken by surprise, Hajun stepped back.
- Taken by surprise, Hajun stepped back.

**지문 속 예문**
- While exploring the campsite, Hajun was approached by Ethan.
- Not knowing what to do, Hajun politely bowed instead.
- Having learned from his previous experience, he immediately offered his hand.
- Looking at his new friends, Hajun reflected on what he had learned.

주의: Having + p.p.는 주절보다 먼저 일어난 동작을 나타낼 수 있습니다.
""",
            "문제": [
                ("_____ what to do, Hajun politely bowed.", ["Not knowing", "Not knew", "Not knows", "Not know"], "Not knowing",
                 "능동의 분사구문으로 knowing을 사용합니다."),
                ("_____ by surprise, Hajun stepped back.", ["Taking", "Taken", "Take", "Takes"], "Taken",
                 "놀라게 된 수동의 의미이므로 과거분사 Taken이 적절합니다."),
                ("_____ from his experience, he offered his hand.", ["Having learned", "Have learned", "Learned having", "Learning have"], "Having learned",
                 "이전 경험을 먼저 배웠다는 선후 관계를 Having + p.p.로 나타냅니다."),
                ("_____ at his new friends, Hajun smiled.", ["Look", "Looked", "Looking", "Looks"], "Looking",
                 "능동의 의미를 나타내는 현재분사 Looking을 사용합니다."),
            ],
        },
    },
}


COMPREHENSION = {
    "초등학교": [
        ("Where is Hajun from?", ["Korea", "The USA", "France", "Thailand"], "Korea"),
        ("What do people do in the USA?", ["Bow", "Shake hands", "Touch noses", "Put their hands together"], "Shake hands"),
        ("What is the French greeting called?", ["Wai", "Hongi", "La bise", "Kia ora"], "La bise"),
        ("What does the wai show?", ["Happiness", "Respect", "Surprise", "Friendship"], "Respect"),
    ],
    "중학교": [
        ("Why was Hajun nervous?", ["He had never met so many people from different countries.", "He was late.", "He lost his bag.", "He did not know Ethan."],
         "He had never met so many people from different countries."),
        ("What is la bise?", ["A handshake", "A cheek greeting", "A bow", "A song"], "A cheek greeting"),
        ("What does the hongi share?", ["Food", "Stories", "Breath", "Books"], "Breath"),
        ("What has Hajun learned that day?", ["Four new ways to say hello", "Four new languages", "Four dances", "Four songs"],
         "Four new ways to say hello"),
    ],
    "고등학교": [
        ("What did Hajun realize after meeting Ethan?", [
            "Gestures can carry different meanings depending on culture.",
            "All cultures use the same greeting.",
            "English is the only way to communicate.",
            "Greetings are not important."
        ], "Gestures can carry different meanings depending on culture."),
        ("What does the hongi symbolize?", [
            "A sense of competition",
            "The sharing of breath and a deep connection",
            "A formal introduction",
            "A celebration"
        ], "The sharing of breath and a deep connection"),
        ("What factors can affect the way the wai is performed?", [
            "Weather and time",
            "Age and social status",
            "Language and location only",
            "Clothing and food"
        ], "Age and social status"),
        ("What is the central message of the passage?", [
            "People should use only familiar greetings.",
            "Cultural understanding involves appreciating the meanings behind behaviors.",
            "All greetings must be performed in the same way.",
            "Words are always more important than gestures."
        ], "Cultural understanding involves appreciating the meanings behind behaviors."),
    ],
}
