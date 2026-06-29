import streamlit as st

# ==========================================
# PAGE CONFIGURATION & CUSTOM CSS
# ==========================================
import base64

def get_base64(image_path):
    with open(image_path, "rb") as f:
        return base64.b64encode(f.read()).decode()

img = get_base64("profile1.jpeg")

st.sidebar.markdown(
    f"""
    <div style="display:flex; justify-content:center; margin-bottom:15px;">
        <img src="data:image/jpeg;base64,{img}"
             style="
                width:120px;
                height:120px;
                border-radius:50%;
                object-fit:cover;
                border:3px solid #ffffff;
                box-shadow:0px 4px 12px rgba(0,0,0,0.3);
             ">
    </div>
    """,
    unsafe_allow_html=True,
)
st.set_page_config(
    page_title="Muhammad Ali | Portfolio",
    page_icon="✍️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for a cleaner, professional look
st.markdown("""
    <style>
    .main-header {
        font-size: 3rem;
        font-weight: 700;
        color: #1E1E1E;
        margin-bottom: 0px;
    }
    .sub-header {
        font-size: 1.5rem;
        font-weight: 400;
        color: #4B4B4B;
        margin-bottom: 2rem;
    }
    .project-title {
        font-size: 1.75rem;
        font-weight: 600;
        color: #004fb0;
        margin-top: 1rem;
        margin-bottom: 1rem;
    }
    .strategy-box {
        background-color: #f0f2f6;
        padding: 1.5rem;
        border-radius: 10px;
        margin-bottom: 1.5rem;
    }
    </style>
""", unsafe_allow_html=True)

# ==========================================
# SIDEBAR NAVIGATION
# ==========================================
st.sidebar.title("Muhammad Ali")
st.sidebar.markdown("### Freelance Writer & Copywriter")
st.sidebar.markdown("---")

page = st.sidebar.radio(
    "Explore Portfolio:",
    ["🏠 Home", 
     "✍️ Copywriting", 
     "📰 Content Writing", 
     "🔎 Proofreading & Editing", 
     "✉️ Email Marketing"]
)

st.sidebar.markdown("---")
st.sidebar.markdown("*Contact Me:*")
st.sidebar.markdown("📧 muhammad.ali.j2306@gmail.com")
st.sidebar.markdown("🔗 LinkedIn Profile(https://www.linkedin.com/in/muhammad-ali-89868741a)")

# ==========================================
# PAGE 1: HOME
# ==========================================
if page == "🏠 Home":
    st.markdown('<p class="main-header">Muhammad Ali</p>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">Words that build authority and drive revenue.</p>', unsafe_allow_html=True)
    
    st.markdown("""
    Welcome to my digital portfolio. I specialize in transforming complex ideas into clear, high-converting copy. 
    Whether you need to humanize AI content, write a viral thread, or craft an email sequence that actually sells, you are in the right place.
    
    ### Core Competencies:
    * *✍️ Copywriting:* High-impact ads and landing pages that turn features into irresistible benefits.
    * *📰 Content Writing:* Authority-building newsletters, LinkedIn posts, and X threads.
    * *🔎 Proofreading:* Surgical editing and AI-humanization that protects your brand's voice.
    * *✉️ Email Marketing:* Conversion-focused funnels that land in the primary inbox.
    
    👈 *Use the sidebar to explore my case studies.*
    """)

# ==========================================
# PAGE 2: COPYWRITING
# ==========================================
elif page == "✍️ Copywriting":
    st.title("Copywriting Projects")
    st.markdown("I take robotic, feature-heavy text and transform it into human, benefit-driven copy that converts.")
    
    tab1, tab2, tab3 = st.tabs(["B2B SaaS (TaskFlow)", "E-commerce (AromaBean)", "Fitness (IronPulse)"])
    
    with tab1:
        st.markdown('<p class="project-title">Project 1: Humanizing B2B Software</p>', unsafe_allow_html=True)
        st.markdown("*Goal:* Turn dry tech jargon into human, benefit-driven copy for a project management tool.")
        
        col1, col2 = st.columns(2)
        with col1:
            st.error("❌ The 'Before' Ad (Robotic)")
            st.markdown("""
            *Headline:* Optimize Your Enterprise Workflows with TaskFlow
            
            "Leverage TaskFlow to fully optimize your organizational workflows today. Our cutting-edge, AI-driven paradigm shifts synergistic collaboration parameters for maximum enterprise efficiency. Seamlessly integrate cross-functional tracking and utilize our comprehensive dashboard metrics to scale your ecosystem. Download our enterprise whitepaper today to unlock unparalleled growth vectors."
            """)
        with col2:
            st.success("🎯 The 'After' Ad (High-Converting)")
            st.markdown("""
            *Headline:* Stop chasing your team for updates. Start crushing your deadlines.
            
            Let’s be honest. Managing a team across endless message threads, messy spreadsheets, and forgotten emails is exhausting. 
            
            That’s why we built *TaskFlow*. 
            
            It’s the simplest, cleanest way to get your projects, your team, and your sanity back on track—all in one place. No confusing setups, no corporate jargon, just pure clarity.
            
            Here is what changes for you on day one:
            * *Goodbye, endless meetings:* See exactly who is working on what, in real-time.
            * *Deadlines that actually stick:* Spot project delays before they happen.
            * *A dashboard you can actually understand:* Clean layouts designed for humans.
            
            👉 *[Try TaskFlow Free for 14 Days]*
            """)

    with tab2:
        st.markdown('<p class="project-title">Project 2: High-Energy E-commerce</p>', unsafe_allow_html=True)
        st.markdown("*Goal:* Replace boring language with a high-energy, high-status lifestyle pull for a coffee brand.")
        
        col1, col2 = st.columns(2)
        with col1:
            st.error("❌ The 'Before' Ad")
            st.markdown("""
            *Headline:* Optimize Your Morning Beverage Consumption
            
            "Utilize AromaBean’s premier coffee configurations to facilitate enhanced morning alertness. Our proprietary beans undergo optimized thermal roasting parameters to deliver standard antioxidant variables and robust flavor profiles."
            """)
        with col2:
            st.success("⚡ The 'After' Ad")
            st.markdown("""
            *Headline:* Ditch the bitter grocery store coffee. Fuel your hustle properly.
            
            If you’re waking up at 6:00 AM to build an empire, a business, or a career, you can’t afford to start your day with stale, burnt coffee that leaves you crashing by noon. 
            
            Meet *AromaBean*. 
            
            We source premium, single-origin beans and roast them in small batches just hours before shipping them straight to your door. The result? A smooth, insanely rich cup of coffee that delivers clean energy and laser-sharp focus—without the jitters.
            
            👉 *[Upgrade Your Fuel Now (15% Off)]*
            """)

    with tab3:
        st.markdown('<p class="project-title">Project 3: Results-Driven Fitness Coaching</p>', unsafe_allow_html=True)
        st.markdown("*Goal:* Shift from cold clinical metrics to a direct, motivating, no-nonsense reality check.")
        
        col1, col2 = st.columns(2)
        with col1:
            st.error("❌ The 'Before' Ad")
            st.markdown("""
            *Headline:* Facilitate Physical Conditioning at IronPulse Today
            
            "Utilize our state-of-the-art facility to optimize your body composition variables. IronPulse offers comprehensive caloric expenditure tracking and biometric movement analysis to maximize muscular hypertrophy."
            """)
        with col2:
            st.success("🔥 The 'After' Ad")
            st.markdown("""
            *Headline:* Tired of guessing in the gym? Let’s build a plan that actually works.
            
            Be honest with yourself: How many Monday mornings have you promised yourself you’d finally stick to a routine, only to give up a few weeks later?
            
            At *IronPulse*, we cut through the fitness noise. No generic workout templates, no starvation diets, and zero fluff. 
            
            We give you a custom-built strength plan, direct coaching on your nutrition, and the exact accountability you need to finally see real, sustainable changes in how you look and feel.
            
            👉 *[Claim Your Free Strategy Session Now]*
            """)

# ==========================================
# PAGE 3: CONTENT WRITING
# ==========================================
elif page == "📰 Content Writing":
    st.title("Content Writing Projects")
    st.markdown("Long-form writing designed to build authority, capture attention, and drive organic engagement.")
    
    tab1, tab2, tab3 = st.tabs(["LinkedIn Ghostwriting", "Viral X (Twitter) Thread", "Authority Newsletter"])
    
    with tab1:
        st.markdown('<p class="project-title">Project 1: The "Ghostwritten" LinkedIn Post</p>', unsafe_allow_html=True)
        st.info("*Target:* Solopreneurs | *Goal:* Build authority and spark conversation in the comments.")
        
        st.markdown("""
        > I used to wear my 14-hour workdays like a badge of honor. 
        > 
        > "I’m hustling," I told myself. 
        > "This is what it takes to win," I whispered at 11 PM, staring at a laptop screen with bloodshot eyes.
        > 
        > But I was lying to myself. I wasn't being productive. I was just being busy.
        > 
        > When you work 14 hours a day, you don't actually have more time. You just have less focus. Because you know you have all night to finish a task, you let a 30-minute job stretch into 3 hours. 
        > 
        > It took a massive burnout for me to finally change my framework. I forced myself to cut my working hours down to just 6 focused hours a day. 
        > 
        > The result? My business grew faster in 3 months than it did in the entire previous year. 
        > 
        > Here is why less time actually creates better results:
        > 
        > 💡 *Parkinson’s Law is real:* Work expands to fill the time available for its completion. 
        > 💡 *Energy > Time:* High-quality output requires high-quality energy. 
        > 💡 *The 80/20 Rule:* 80% of your results come from 20% of your efforts. 
        > 
        > Stop measuring your worth by how exhausted you are at the end of the day. Work hard. But work smart enough to know when to shut the laptop down.
        > 
        > 💬 *What about you?* Do you track your productivity by hours spent or by results achieved? Let me know below.
        """)

    with tab2:
        st.markdown('<p class="project-title">Project 2: The Educational X (Twitter) Thread</p>', unsafe_allow_html=True)
        st.info("*Target:* Young Professionals | *Goal:* Break down finance into digestible mental models.")
        
        st.markdown("""
        > *1/7* > 90% of financial stress isn't a math problem. It's a psychology problem. 
        > Here are 5 mental frameworks that will save you 10+ hours of money anxiety every single month. 🧵👇
        > 
        > *2/7* > *Framework 1: The "Hourly Wage" Rule*
        > Before buying something non-essential, divide the price by your hourly wage. Is that $150 jacket actually worth 6 hours of your life? If you hesitate, don't buy it.
        > 
        > *3/7* > *Framework 2: The "Pay Yourself First" System*
        > Stop saving what is left after spending. Spend what is left after saving. Automate 20% of your paycheck directly into savings the minute it hits your account.
        > 
        > *4/7* > *Framework 3: The 72-Hour Cart Rule*
        > See something you want online? Put it in the cart and walk away for 3 days. 9 times out of 10, the immediate dopamine hit fades.
        > 
        > *5/7* > *Framework 4: The Baseline Audit*
        > Map out your non-negotiable fixed costs (rent, utilities, groceries). Keep this number under 50% of your take-home pay, and you will never feel suffocated.
        > 
        > *6/7* > *Framework 5: Rich vs. Wealthy*
        > Rich is loud. Wealthy is silent. Always optimize for peace of mind, not status.
        > 
        > *7/7* > *TL;DR:*
        > 1. Price things in hours.
        > 2. Automate savings.
        > 3. Wait 72 hours.
        > 4. Fixed costs < 50%.
        > 5. Optimize for peace.
        """)

    with tab3:
        st.markdown('<p class="project-title">Project 3: The High-Value Newsletter</p>', unsafe_allow_html=True)
        st.info("*Target:* Creators & Freelancers | *Goal:* Build deep trust by validating a common pain point.")
        
        st.markdown("""
        *Subject:* The "Content Treadmill" is a trap. Here is your escape plan.
        
        > Hey there,
        > 
        > If you've been feeling completely exhausted by the pressure to post on social media every single day, I need you to take a deep breath. You aren't doing it wrong. The system is just rigged to make you feel like you're always falling behind.
        > 
        > If you want to survive (and actually grow), you have to get off the treadmill. Here is the 3-step escape plan I use to stay consistent without burning out:
        > 
        > *1. The "Turkey" Method of Repurposing*
        > Stop cooking a new meal every day. Write one high-quality piece of content on Sunday (your turkey). Then, slice it up. One newsletter can become three tweets and a video script.
        > 
        > *2. Pick One Platform and Ignore the Rest*
        > You do not need to be on TikTok, X, LinkedIn, and Instagram. Pick one. Delete the other apps from your phone.
        > 
        > *3. Schedule "Dark Days"*
        > Pick two days a week where you do not post, do not check analytics, and do not open social media. 
        > 
        > You are building a business, not a content factory. Focus on quality, build a sustainable system, and give yourself permission to log off.
        > 
        > Talk next week,
        > 
        > *Muhammad Ali*
        > 
        > P.S. Which of these three steps are you going to implement this week? Reply to this email and let me know—I read every single one.
        """)

# ==========================================
# PAGE 4: PROOFREADING & AI
# ==========================================
elif page == "🔎 Proofreading & Editing":
    st.title("Proofreading & AI-Humanization")
    st.markdown("You don’t just need someone to spot typos—you need someone to make your writing sound human, professional, and effortless.")
    
    tab1, tab2, tab3 = st.tabs(["AI-Generated SEO Blog", "Translated Website", "High-Stakes Pitch"])
    
    with tab1:
        st.markdown('<p class="project-title">Project 1: Humanizing AI-Generated SEO Content</p>', unsafe_allow_html=True)
        st.markdown("*The Problem:* A client generated a blog intro using AI. It was packed with passive voice and cliché buzzwords.")
        
        st.warning("❌ The 'Before' Text (Raw AI Output)")
        st.markdown("> In today’s rapidly evolving digital landscape, it is imperative to note that the paradigm of remote work has become increasingly ubiquitous. Furthermore, leveraging synergistic communication tools is vital to foster unprecedented collaboration amongst decentralized team members.")
        
        st.success("🎯 The 'After' Text (My Humanized Rewrite)")
        st.markdown("> Remote work isn’t just a temporary trend anymore—it is the default way modern companies operate. But managing a team from your living room comes with its own unique set of headaches. If you want to keep your remote team connected, you have to start building smarter, asynchronous communication habits.")
        
        st.markdown("*🔍 My Editing Strategy:* Eliminated AI tells ('rapidly evolving'), activated the voice, and injected human empathy.")

    with tab2:
        st.markdown('<p class="project-title">Project 2: Polishing a Translated "About Us" Page</p>', unsafe_allow_html=True)
        st.markdown("*The Problem:* A foreign tech startup translated their website, but the grammar was clunky and unnatural.")
        
        st.warning("❌ The 'Before' Text (Direct Translation)")
        st.markdown("> We are making the best software for the businesses since 2018. Our team of highly dedicateds is always looking to give you the top tier solutions. We believe to make your workflows very fast and not hard for your employees.")
        
        st.success("🎯 The 'After' Text (My Polished Edit)")
        st.markdown("> We have been building premium business software since 2018. Our dedicated team is obsessed with delivering top-tier solutions designed with one goal in mind: making your internal workflows faster, smarter, and completely effortless.")
        
        st.markdown("*🔍 My Editing Strategy:* Corrected ESL syntax, elevated the vocabulary ('completely effortless' instead of 'not hard'), and protected the brand's native authority.")

    with tab3:
        st.markdown('<p class="project-title">Project 3: Tightening a High-Stakes Cold Pitch</p>', unsafe_allow_html=True)
        st.markdown("*The Problem:* A consultant wrote an outreach email that was wordy, presumptuous, and buried the value proposition.")
        
        st.warning("❌ The 'Before' Text (Wordy & Weak)")
        st.markdown("> I am writing this email to you today because I have noticed that your company is currently struggling with their sales process. I have a whole lot of experience in this specific field of work, and I would love to hop on a quick call with you sometime soon.")
        
        st.success("🎯 The 'After' Text (Crisp & Professional)")
        st.markdown("> I noticed your team is actively scaling its sales department, but you might be running into bottlenecks with lead qualification. I’ve helped three similar SaaS companies streamline their pipelines this year, and I’d love to share the exact framework we used. Are you open to a brief chat this Thursday?")
        
        st.markdown("*🔍 My Editing Strategy:* Cut the fluff, softened the aggressive assumptions into professional observations, and strengthened the Call to Action.")

# ==========================================
# PAGE 5: EMAIL MARKETING
# ==========================================
elif page == "✉️ Email Marketing":
    st.title("Email Marketing & Funnels")
    st.markdown("Social media builds an audience, but email drives the revenue. I write highly optimized, conversion-focused emails.")
    
    tab1, tab2, tab3 = st.tabs(["E-commerce Abandoned Cart", "SaaS Onboarding", "B2B Cold Outreach"])
    
    with tab1:
        st.markdown('<p class="project-title">Project 1: The E-commerce "Abandoned Cart" Email</p>', unsafe_allow_html=True)
        st.info("*Strategy:* Triggered 2 hours after abandonment. Uses a mix of humor, urgency, and a small incentive to recover the lost sale.")
        
        st.markdown("""
        *Subject:* Your cart is having separation anxiety 🥺
        
        > Hey [Name],
        > 
        > We noticed you left some amazing gear in your cart, and to be honest, it’s looking a little lonely in there. 
        > 
        > Good news: We saved your items for you! 
        > Bad news: Our warehouse moves fast, and we can only hold them for the next 24 hours before they go back on the shelves. 
        > 
        > Because we really want you to experience the best sleep of your life, here is a little something to help you cross the finish line:
        > 
        > Use code *COMEBACK10* at checkout for *10% off your entire order.*
        > 
        > 👉 *[Click here to finish checking out]*
        > 
        > Best, 
        > The Brand Team
        """)

    with tab2:
        st.markdown('<p class="project-title">Project 2: The SaaS Welcome & Onboarding Email</p>', unsafe_allow_html=True)
        st.info("*Strategy:* Cuts out fluff and directs new trial users to one single, high-value action to prevent immediate churn.")
        
        st.markdown("*Subject:* Welcome to [App Name]! Let’s get your first project set up.> Hi [Name],> > Welcome aboard! We built [App Name] to help you cut your meeting times in half. > > I know learning a new tool can feel overwhelming, so we are going to keep this incre")