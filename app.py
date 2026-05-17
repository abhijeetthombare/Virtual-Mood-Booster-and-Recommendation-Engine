import streamlit as st
import random

# पेज कॉन्फिगरेशन
st.set_page_config(page_title="Modern Marathi AI Mood Booster", page_icon="🔱", layout="centered")

# १. थोर पुरुषांच्या विचारांचा कधीही न संपणारा एआई जनरेटर
def get_marathi_heroes_motivation(mood):
    shivaji_maharaj = [
        "🚩 'स्वतःचे राजे व्हा... स्वतःचे साम्राज्य निर्माण करा. नशीब नको, मनगटातील ताकद महत्त्वाची!' - छत्रपती शिवाजी महाराज",
        "🚩 'शत्रूला कमजोर समजू नका आणि बलवान समजून घाबरू नका, फक्त स्वतःच्या कर्तृत्वावर विश्वास ठेवा.' - छत्रपती शिवाजी महाराज",
        "🚩 'जेव्हा ध्येय जिद्दीचे असते, तेव्हा यशाचे मार्ग स्वतःहून मोकळे होतात.' - छत्रपती शिवाजी महाराज",
        "🚩 'स्वातंत्र्य हा एक वरदान आहे, जो प्रत्येकाला मिळवण्याचा अधिकार आहे.' - छत्रपती शिवाजी महाराज"
    ]
    
    ambedkar = [
        "💪 'शिका, संघटित व्हा आणि संघर्ष करा!' - डॉ. बाबासाहेब आंबेडकर",
        "💪 'मनाचे स्वातंत्र्य हेच खरे स्वातंत्र्य आहे, अन्यथा गुलामगिरीला अंत नाही.' - डॉ. बाबासाहेब आंबेडकर",
        "💪 'जो इतिहास विसरतो, तो कधीही नवीन इतिहास घडवू शकत नाही.' - डॉ. बाबासाहेब आंबेडकर",
        "💪 'आयुष्य हे मोठे असण्यापेक्षा थोर असणे जास्त गरजेचे आहे.' - डॉ. बाबासाहेब आंबेडकर"
    ]
    
    vivekanand = [
        "⚡ 'उठा, जागे व्हा आणि ध्येय सिद्ध झाल्याशिवाय थांबू नका!' - स्वामी विवेकानंद",
        "⚡ 'स्वतःला कमजोर समजणे हे जगातील सर्वात मोठे पाप आहे.' - स्वामी विवेकानंद",
        "⚡ 'ब्रह्मांडातली सगळी शक्ती आधीच आपल्यात आहे, आपणच आपल्या डोळ्यांवर हात ठेवून अंधार म्हणतोय.' - स्वामी विवेकानंद",
        "⚡ 'एक विचार घ्या. त्या विचाराला आपले जीवन बनवा. त्याच्याच बद्दल विचार करा, त्याचीच स्वप्ने पहा!' - स्वामी विवेकानंद"
    ]
    
    apj_kalam = [
        "🚀 'स्वप्न ती नसतात जी आपण झोपेत पाहतो, स्वप्न ती असतात जी आपल्याला झोपू देत नाहीत!' - डॉ. एपीजे अब्दुल कलाम",
        "🚀 'जर तुम्हाला सूर्यासारखे चमकयचे असेल, तर आधी सूर्यासारखे जळायला शिका.' - डॉ. एपीजे अब्दुल कलाम",
        "🚀 'अपयश ही कधीही शेवटची गोष्ट नसते, कारण F.A.I.L चा अर्थ First Attempt In Learning असा होतो.' - डॉ. एपीजे अब्दुल कलाम",
        "🚀 'तुमचे भविष्य तुम्ही बदलू शकत नाही, पण तुम्ही तुमच्या सवयी बदलू शकता आणि या सवयी tenure तुमचे भविष्य बदलतील!' - डॉ. एपीजे अब्दुल कलाम"
    ]
    
    all_quotes = shivaji_maharaj + ambedkar + vivekanand + apj_kalam
    
    if "Josh" in mood:
        josh_pool = shivaji_maharaj + vivekanand + [random.choice(ambedkar), random.choice(apj_kalam)]
        return random.choice(josh_pool)
    elif "Sukoon" in mood:
        return random.choice(apj_kalam + ambedkar)
    else:
        return random.choice(all_quotes)

# २. यूट्यूबवरून गाण्यांचे ऑटो-सजेस्ट इंजिन
def ai_auto_suggest_song(mood):
    keywords = {
        "🔥 Josh Mode (Full Energy)": [
            "Shivaji Maharaj pawada rock mix", "Marathi josh songs hit", 
            "Hindi motivational songs gym", "Aarambh hai prachand rock version"
        ],
        "🌿 Sukoon Mode (Chai & Relax)": [
            "Marathi calm acoustic songs", "Arijit singh lofi chill songs", 
            "Mauli Mauli Vitthal lofi", "Bollywood soothing instrumental"
        ],
        "🚀 Mast Maula (Tech & Fun)": [
            "Trending marathi mashup 2026", "Ritviz pop non stop", 
            "Ajay atul high energy beats", "Hindi indie trending strings"
        ]
    }
    
    chosen_search = random.choice(keywords[mood])
    search_query = chosen_search.replace(" ", "+") + f"+{random.randint(1,100)}"
    final_url = f"https://www.youtube.com/results?search_query={search_query}"
    
    return chosen_search.title(), final_url

# ३. मूडनुसार बदलणारे कडक मराठमोळे चॅलेंज जनरेटर
def get_dynamic_marathi_challenge(mood):
    challenges = {
        "🔥 Josh Mode (Full Energy)": [
            "🚩 कंबर कसा! सलग १५ डबलबार किंवा २५ जोर (Push-ups) मारा आणि रक्तातील जोश वाढवा!",
            "💻 'मावळा फोकस'! मोबाईल बाजूला ठेवा आणि पुढची २० मिनिटे न थांबता कठीण कोड लिहून काढा.",
            "🔥 १० ताठ बैठका मारा आणि आपल्या पाठीचा कणा मजबूत करून पुन्हा कामाला लागा!",
            "🚀 एक पाऊल पुढे! तुमच्या कोडमधील एखादा कठीण बग (Bug) शोधून त्याला पराभूत करण्याचे चॅलेंज घ्या."
        ],
        "🌿 Sukoon Mode (Chai & Relax)": [
            "☕ 'चहाची वेळ'! स्क्रीन पूर्णपणे बंद करा, एक घोट पाणी किंवा कडक चहा प्या आणि खिडकीबाहेर शांतपणे पहा.",
            "🌿 'मनःशांती'! पाठीचा कणा ताठ ठेवून बसा, डोळे मिटा आणि १० वेळा संथ गतीने दीर्घ श्वास घ्या आणि सोडा.",
            "🌾 'डिजिटल डिटॉक्स'! पुढील ३ मिनिटे लॅपटॉपच्या कीबोर्डला हात न लावता फक्त शांत बसा.",
            "🧘‍♂️ तुमचे खांदे सैल सोडा आणि मानेला डावीकडून उजवीकडे हळूवार गोल फिरवून आराम द्या."
        ],
        "🚀 Mast Maula (Tech & Fun)": [
            "🧠 'बुद्धीबळ चॅलेंज'! पायथॉनची कोणतीही एक नवीन मजेदार ट्रिक किंवा लायब्ररी गुगलवर २ मिनिटे शोधा.",
            "💡 एका कोऱ्या कागदावर तुमच्या पुढच्या मोठ्या प्रोजेक्टची कल्पना मराठीत किंवा साध्या शब्दात लिहून काढा.",
            "🍿 'माहितीचा खजिना'! यूट्यूबवर एखादा भारतीय गड-किल्ल्याचा इतिहास किंवा 'Tech Architecture' चा ५ मिनिटांचा व्हिडिओ पहा.",
            "🎨 तुमच्या चालू असलेल्या कोडिंग प्रोजेक्टच्या फाईल्स आणि डेस्कटॉपची स्क्रीन एकदम स्वच्छ (Clean) करा."
        ]
    }
    return random.choice(challenges[mood])

# === UI डिझाइन ===
st.title("🔱 Modern Marathi AI Mood Booster Engine")
st.subheader("थोर पुरुषांचे अस्सल मराठी विचार आणि कधीही न संपणारी हिंदी-मराठी गाणी!")

mood_options = [
    "🔥 Josh Mode (Full Energy)", 
    "🌿 Sukoon Mode (Chai & Relax)", 
    "🚀 Mast Maula (Tech & Fun)"
]
selected_mode = st.selectbox("तुमचा आत्ताचा मूड निवडा:", options=mood_options)

if st.button("⚡ Infinite AI Engine ॲक्टिव्हेट करा", use_container_width=True):
    st.divider()
    
    # १. थोर पुरुषांचे मराठी मोटिव्हेशन जनरेशन
    st.markdown("### 🤖 थोर पुरुषांचे प्रेरणादायी विचार")
    with st.spinner('AI विचार क्युरेट करत आहे...'):
        marathi_motivation = get_marathi_heroes_motivation(selected_mode)
        st.info(marathi_motivation)
        
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 🎵 एआय ऑटो-सुचवलेले गाणे")
        song_tag, youtube_link = ai_auto_suggest_song(selected_mode)
        st.write(f"🎧 **Vibe:** {song_tag}")
        st.link_button("▶️ थेट YouTube वर प्ले करा", youtube_link, use_container_width=True)
            
    with col2:
        st.markdown("### 🎯 आजचे इन्स्टंट चॅलेंज")
        # आता इथे प्रत्येक वेळी रँडम मराठमोळे चॅलेंज येईल
        marathi_challenge = get_dynamic_marathi_challenge(selected_mode)
        st.warning(marathi_challenge)

st.divider()
st.caption("🔱 १००% एआय ऑटो-ड्रिव्हन सिस्टीम | थोर पुरुषांचे विचार | मरठमोळे चॅलेंजेस")