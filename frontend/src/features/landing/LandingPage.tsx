import { useRef } from "react";
import { Link } from "react-router";
import { motion, useScroll, useTransform } from "motion/react";
import {
  ArrowDown,
  ArrowRight,
  ArrowUpRight,
  BookOpenText,
  CalendarCheck2,
  Check,
  ChevronDown,
  FileText,
  Languages,
  LockKeyhole,
  MessageSquareText,
  Quote,
  Sparkles,
  Upload,
  Workflow,
} from "lucide-react";
import { Brand } from "../../components/Brand";

const appear = { hidden: { opacity: 0, y: 22 }, visible: { opacity: 1, y: 0 } };
const heroParent = {
  visible: { transition: { staggerChildren: 0.13, delayChildren: 0.12 } },
};

function HeroComposition() {
  return (
    <div
      className="hero-art"
      aria-label="Illustration of a document workspace with a cited answer"
    >
      <div className="art-orbit art-orbit--one" />
      <div className="art-orbit art-orbit--two" />
      <motion.div
        className="paper-card paper-card--back"
        initial={{ opacity: 0, y: 30, rotate: 12 }}
        animate={{ opacity: 1, y: 0, rotate: 9 }}
        transition={{ delay: 0.35, duration: 0.9, ease: [0.22, 1, 0.36, 1] }}
      >
        <div className="paper-tab">HANDBOOK · 2025</div>
        <div className="paper-title-lines">
          <i />
          <i />
          <i />
        </div>
        <div className="paper-section-label">CHAPTER 04</div>
        <div className="paper-copy-lines">
          <i />
          <i />
          <i />
          <i />
          <i />
          <i />
        </div>
        <div className="paper-highlight" />
      </motion.div>
      <motion.div
        className="paper-card paper-card--front"
        initial={{ opacity: 0, y: 38, rotate: -7 }}
        animate={{ opacity: 1, y: 0, rotate: -5 }}
        transition={{ delay: 0.18, duration: 0.85, ease: [0.22, 1, 0.36, 1] }}
      >
        <div className="paper-topline">
          <span>DOCUMIND LIBRARY</span>
          <span>PDF · 24</span>
        </div>
        <div className="paper-lines-hero">
          <i />
          <i />
          <i />
          <i />
          <i />
        </div>
        <div className="paper-highlight paper-highlight--front" />
        <div className="paper-stamp">
          <BookOpenText size={15} /> P. 24
        </div>
      </motion.div>
      <motion.div
        className="answer-float"
        initial={{ opacity: 0, y: 22, scale: 0.96 }}
        animate={{ opacity: 1, y: 0, scale: 1 }}
        transition={{
          delay: 0.68,
          type: "spring",
          stiffness: 120,
          damping: 18,
        }}
      >
        <div className="answer-float-head">
          <span className="answer-spark">
            <Sparkles size={13} />
          </span>
          <span>GROUNDED ANSWER</span>
          <span className="answer-live">
            <i />2 sources
          </span>
        </div>
        <p>
          Students need at least <strong>75% attendance</strong> in each course.
        </p>
        <div className="answer-source-link">
          <span className="source-link-number">1</span>
          <span>Academic Handbook</span>
          <small>p. 24</small>
          <ArrowUpRight size={13} />
        </div>
      </motion.div>
      <motion.div
        className="floating-note floating-note--top"
        initial={{ opacity: 0, x: 10 }}
        animate={{ opacity: 1, x: 0 }}
        transition={{ delay: 0.9 }}
      >
        <Languages size={14} /> English · తెలుగు · हिन्दी
      </motion.div>
      <motion.div
        className="floating-note floating-note--bottom"
        initial={{ opacity: 0, x: -10 }}
        animate={{ opacity: 1, x: 0 }}
        transition={{ delay: 1.05 }}
      >
        <CalendarCheck2 size={15} />
        <span>
          <b>28 MAY</b>
          <small>Deadline found</small>
        </span>
      </motion.div>
      <div className="hero-art-caption">
        <span>01</span> FROM PAGES TO CLARITY
      </div>
    </div>
  );
}

export function LandingPage() {
  const storyRef = useRef<HTMLElement>(null);
  const { scrollYProgress } = useScroll({
    target: storyRef,
    offset: ["start start", "end start"],
  });
  const artY = useTransform(scrollYProgress, [0, 1], [0, 120]);
  return (
    <div className="landing">
      <header className="landing-nav">
        <Brand />
        <nav aria-label="Landing navigation">
          <a href="#product">Product</a>
          <a href="#how-it-works">How it works</a>
          <a href="#languages">Languages</a>
        </nav>
        <div className="landing-nav-actions">
          <Link to="/app" className="landing-login">
            Open workspace <ArrowUpRight size={14} />
          </Link>
          <Link className="button button--primary landing-nav-cta" to="/app">
            Explore preview <ArrowRight size={15} />
          </Link>
        </div>
      </header>
      <main>
        <section className="landing-hero" ref={storyRef}>
          <div className="hero-grid-texture" />
          <div className="landing-hero-copy">
            <motion.p
              className="landing-kicker"
              initial={{ opacity: 0, y: 10 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ duration: 0.55 }}
            >
              <span className="kicker-dot" /> YOUR DOCUMENTS, IN A NEW LIGHT
            </motion.p>
            <motion.h1 initial="hidden" animate="visible" variants={heroParent}>
              <motion.span variants={appear}>Every document.</motion.span>
              <motion.span variants={appear}>One intelligent</motion.span>
              <motion.span className="hero-last-line" variants={appear}>
                workspace<span className="heading-period">.</span>
              </motion.span>
            </motion.h1>
            <motion.p
              className="landing-hero-description"
              initial={{ opacity: 0, y: 12 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ delay: 0.55, duration: 0.55 }}
            >
              Understand your documents, find reliable answers and stay ahead of
              important deadlines — all in one place.
            </motion.p>
            <motion.div
              className="hero-actions"
              initial={{ opacity: 0, y: 10 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ delay: 0.68 }}
            >
              <Link to="/app" className="button button--primary">
                Explore the workspace <ArrowRight size={16} />
              </Link>
              <a href="#product" className="quiet-link">
                See how it works <ArrowDown size={14} />
              </a>
            </motion.div>
            <motion.div
              className="hero-proof"
              initial={{ opacity: 0 }}
              animate={{ opacity: 1 }}
              transition={{ delay: 1.05 }}
            >
              <div className="proof-avatars">
                <i>H</i>
                <i>A</i>
                <i>R</i>
              </div>
              <span>Built for the things worth remembering.</span>
            </motion.div>
          </div>
          <motion.div className="hero-art-wrap" style={{ y: artY }}>
            <HeroComposition />
          </motion.div>
          <a href="#product" className="scroll-cue">
            <span>SCROLL TO EXPLORE</span>
            <ChevronDown size={14} />
          </a>
          <div className="hero-side-note">
            DOCUMENT INTELLIGENCE <i>·</i> MADE HUMAN
          </div>
        </section>

        <section className="trust-strip">
          <span>ONE CLEARER WAY TO WORK WITH DOCUMENTS</span>
          <div>
            <i>
              <FileText size={15} /> Handbooks
            </i>
            <i>
              <Workflow size={15} /> Policies
            </i>
            <i>
              <Quote size={15} /> Research
            </i>
            <i>
              <CalendarCheck2 size={15} /> Deadlines
            </i>
          </div>
        </section>

        <section className="story-section story-section--dark" id="product">
          <div className="section-index">
            <span>01 / THE IDEA</span>
            <span>LESS SEARCHING, MORE KNOWING</span>
          </div>
          <div className="story-grid">
            <motion.div
              className="story-copy"
              initial="hidden"
              whileInView="visible"
              viewport={{ once: true, amount: 0.3 }}
              variants={{ visible: { transition: { staggerChildren: 0.1 } } }}
            >
              <motion.p className="eyebrow-light" variants={appear}>
                A calmer way through the fine print
              </motion.p>
              <motion.h2 variants={appear}>
                Your documents have the answers.
                <br />
                <em>Let’s find them.</em>
              </motion.h2>
              <motion.p className="story-body" variants={appear}>
                Long handbooks. Important circulars. That one clause you know
                you read. DocuMind brings the details forward, then shows you
                exactly where they came from.
              </motion.p>
              <motion.a
                className="text-link text-link--light"
                href="#how-it-works"
                variants={appear}
              >
                A closer look <ArrowRight size={15} />
              </motion.a>
            </motion.div>
            <motion.div
              className="story-visual story-visual--index"
              initial={{ opacity: 0, x: 18 }}
              whileInView={{ opacity: 1, x: 0 }}
              viewport={{ once: true }}
              transition={{ duration: 0.7 }}
            >
              <div className="index-paper">
                <span className="index-number">04</span>
                <span className="index-label">STUDENT HANDBOOK</span>
                <h3>
                  Attendance
                  <br />& assessment
                </h3>
                <div className="index-paper-rule" />
                <p>
                  Minimum attendance
                  <br />
                  requirement
                </p>
                <div className="index-highlight">
                  <Check size={13} /> 75% per course
                </div>
                <span className="index-footer">ACADEMIC YEAR 2025—26</span>
              </div>
              <div className="visual-caption">
                <span>THE RIGHT DETAIL, IN CONTEXT</span>
                <span>FIG. 01</span>
              </div>
            </motion.div>
          </div>
        </section>

        <section className="capabilities-section">
          <div className="section-index">
            <span>02 / WHAT IT DOES</span>
            <span>THOUGHTFUL BY DESIGN</span>
          </div>
          <div className="capabilities-intro">
            <p className="eyebrow">A little less digging</p>
            <h2>
              From the first page
              <br />
              to the next step.
            </h2>
            <p>
              One workspace that helps you understand what’s there and remember
              what matters.
            </p>
          </div>
          <div className="capability-grid">
            <motion.article
              className="capability-card capability-card--wide"
              whileHover={{ y: -4 }}
              transition={{ duration: 0.22 }}
            >
              <div className="capability-meta">
                <span>01</span>
                <span>DOCUMENT INTELLIGENCE</span>
              </div>
              <div className="capability-visual capability-visual--doc">
                <div className="cap-mini-page">
                  <div className="mini-page-head" />
                  <div className="mini-page-line" />
                  <div className="mini-page-line short" />
                  <div className="mini-page-highlight" />
                  <div className="mini-page-line" />
                  <div className="mini-page-line short" />
                  <span>p. 24</span>
                </div>
                <div className="mini-answer">
                  <span>
                    <Sparkles size={12} /> ANSWER
                  </span>
                  <b>75% attendance</b>
                  <small>Found in your handbook</small>
                </div>
                <div className="mini-connector" />
              </div>
              <h3>
                Ask naturally.
                <br />
                <em>Get a grounded answer.</em>
              </h3>
              <p>
                Find the detail you need, with the page reference to back it up.
              </p>
            </motion.article>
            <motion.article
              id="languages"
              className="capability-card"
              whileHover={{ y: -4 }}
              transition={{ duration: 0.22 }}
            >
              <div className="capability-meta">
                <span>02</span>
                <span>MADE FOR LANGUAGES</span>
              </div>
              <div className="language-art">
                <span className="language-orbit" />
                <b>అ</b>
                <i>अ</i>
                <small>A</small>
                <span className="language-label">EN · తెలుగు · हिन्दी</span>
              </div>
              <h3>
                Ask in your
                <br />
                own language.
              </h3>
              <p>
                Move across English, Telugu and Hindi with more natural
                questions.
              </p>
            </motion.article>
            <motion.article
              className="capability-card"
              whileHover={{ y: -4 }}
              transition={{ duration: 0.22 }}
            >
              <div className="capability-meta">
                <span>03</span>
                <span>NEVER LOSE THE SOURCE</span>
              </div>
              <div className="citation-art">
                <div className="citation-art-answer">
                  <span>ANSWER</span>
                  <i />
                  <i />
                  <i />
                </div>
                <div className="citation-dot citation-dot--one">1</div>
                <div className="citation-dot citation-dot--two">2</div>
                <div className="citation-page">
                  <span>HANDBOOK</span>
                  <i />
                  <i />
                  <b>75% attendance</b>
                  <i />
                </div>
              </div>
              <h3>
                Good answers
                <br />
                show their work.
              </h3>
              <p>
                Every answer points back to its source page. No more “where did
                that come from?”
              </p>
            </motion.article>
            <motion.article
              className="capability-card capability-card--wide capability-card--deadline"
              whileHover={{ y: -4 }}
              transition={{ duration: 0.22 }}
            >
              <div className="capability-meta">
                <span>04</span>
                <span>DEADLINE DISCOVERY</span>
              </div>
              <div className="deadline-art">
                <div className="deadline-art-calendar">
                  <span>MAY 2026</span>
                  <strong>28</strong>
                  <i>THURSDAY</i>
                </div>
                <div className="deadline-art-detail">
                  <span>
                    <CalendarCheck2 size={14} /> DATE FOUND IN DOCUMENT
                  </span>
                  <b>Scholarship application closes</b>
                  <small>Scholarship Guidelines · p. 8</small>
                </div>
                <div className="deadline-check">
                  <Check size={16} />
                </div>
              </div>
              <h3>
                Important dates,
                <br />
                <em>kept in sight.</em>
              </h3>
              <p>
                Spot the dates buried in the pages and bring them into your
                plans.
              </p>
            </motion.article>
          </div>
        </section>

        <section className="language-band">
          <div className="language-band-copy">
            <span className="eyebrow-light">
              THREE LANGUAGES, ONE WORKSPACE
            </span>
            <h2>
              Knowledge doesn’t
              <br />
              have a single language.
            </h2>
            <p>
              Ask in the language that feels natural. Find clarity across
              English, Telugu and Hindi documents.
            </p>
            <div className="language-tags">
              <span>
                English <i>EN</i>
              </span>
              <span>
                తెలుగు <i>TE</i>
              </span>
              <span>
                हिन्दी <i>HI</i>
              </span>
            </div>
          </div>
          <div className="language-band-mark">
            <span>అ</span>
            <i>अ</i>
            <b>A</b>
            <div className="language-band-ring" />
          </div>
        </section>

        <section className="how-section" id="how-it-works">
          <div className="section-index">
            <span>03 / HOW IT WORKS</span>
            <span>THREE SIMPLE MOVES</span>
          </div>
          <div className="how-heading">
            <p className="eyebrow">A little more clarity</p>
            <h2>
              From upload to <em>understood.</em>
            </h2>
          </div>
          <div className="steps-grid">
            <article>
              <span className="step-number">01</span>
              <span className="step-icon">
                <Upload size={18} />
              </span>
              <h3>Bring the document</h3>
              <p>
                Add a handbook, policy, circular or research paper to your
                private workspace.
              </p>
            </article>
            <div className="step-connector">
              <span>→</span>
            </div>
            <article>
              <span className="step-number">02</span>
              <span className="step-icon">
                <MessageSquareText size={18} />
              </span>
              <h3>Ask what matters</h3>
              <p>
                Use your own words and language to get to the important parts
                faster.
              </p>
            </article>
            <div className="step-connector">
              <span>→</span>
            </div>
            <article>
              <span className="step-number">03</span>
              <span className="step-icon">
                <CalendarCheck2 size={18} />
              </span>
              <h3>Keep the next step</h3>
              <p>
                See the source page, confirm key dates and stay ahead of what’s
                due.
              </p>
            </article>
          </div>
        </section>

        <section className="closing-cta">
          <div className="closing-ornament closing-ornament--one" />
          <div className="closing-ornament closing-ornament--two" />
          <span className="eyebrow-light">
            <LockKeyhole size={13} /> YOUR DOCUMENTS, YOUR WORKSPACE
          </span>
          <h2>
            Make room for
            <br />
            <em>what matters.</em>
          </h2>
          <p>See how your documents could work a little harder for you.</p>
          <Link className="button button--light" to="/app">
            Explore the workspace <ArrowRight size={15} />
          </Link>
        </section>
      </main>
      <footer className="landing-footer">
        <Brand />
        <span>Thoughtful answers, with the page to prove it.</span>
        <div>
          <a href="#product">Product</a>
          <a href="#how-it-works">How it works</a>
          <Link to="/app">
            Workspace preview <ArrowUpRight size={13} />
          </Link>
        </div>
        <small>© 2026 DocuMind AI · UI preview</small>
      </footer>
    </div>
  );
}
