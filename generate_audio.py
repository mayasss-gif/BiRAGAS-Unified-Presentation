"""Generate all 12 slide narrations using Microsoft Edge Neural TTS (Ava voice)."""
import asyncio
import edge_tts
import os

OUTDIR = os.path.dirname(os.path.abspath(__file__))
VOICE = "en-US-AvaNeural"
RATE = "-5%"       # slightly slower than default for warmth
PITCH = "+2Hz"     # subtle lift

NARRATIONS = {
    1: """Welcome to BiRAGAS Unified.
Ayass Bioscience is proud to present... the Autonomous Bioinformatics Discovery Engine.
So — picture this.
A single platform that takes raw genomic data... and turns it into real, actionable CRISPR insights.
Eight hundred and thirty-seven Python modules — all working together, autonomously — revealing the hidden architecture of disease.
That world is here.
And I'm really excited to walk you through it.""",

    2: """Let's start with something every researcher knows too well.
The tools we use today? They're fragmented. Completely disconnected.
You run your DEG analysis in one tool... pathway enrichment in another... CRISPR design? That's a third one entirely.
There's no cross-talk. No integration. And critical connections just get lost.
And here's what really hurts.
Most of these platforms? They find correlations. Not causation.
And that difference — that one word — costs the pharma industry two-point-six billion dollars... per failed drug.
We built BiRAGAS because we believe researchers deserve so much better than this.""",

    3: """Our vision is — honestly — beautifully simple.
One platform. Every answer.
BiRAGAS brings eight hundred and thirty-seven modules together, across twenty-eight specialized engines, into one autonomous system.
So what makes us different?
Well... we don't just analyze genes — we actually design the CRISPR guides to edit them.
We don't just find targets — we predict the resistance mechanisms that would defeat them.
And we don't just rank pathways — we prove causality, through Mendelian Randomization and Pearl's do-calculus.
Upload your data, let twenty-eight engines work in parallel, and get results with publication-ready visualizations. That's the whole flow.""",

    4: """So let me show you what's inside.
Sixteen integrated tool suites. One unified experience.
Guide Design — supporting six nuclease platforms. Cas9, Cas12a, and the entire Cas13 family for RNA targeting.
Knockout Prediction — with a seven-method ensemble across four-hundred-twenty-one-thousand configurations.
And then... our Combination engine. This one is ambitious.
Twelve synergy models predicting across eighty-eight-point-nine billion cross-modal combinations.
On top of that: a complete causality framework, RNA base editing, ACE scoring, DEG analysis, pathway enrichment, drug discovery, immune deconvolution, single-cell, multi-omics, GWAS, perturbation analysis —
and a full end-to-end pipeline that runs everything together.""",

    5: """Now let me take you a little deeper — into the heart of BiRAGAS: the CRISPR engine.
For guide design, we support six nuclease platforms.
SpCas9 and SaCas9 for DNA knockout. Cas12a for multiplexed editing.
And the Cas13 family — Cas13d, CasRx, Cas13a for RNA knockdown —
and dCas13 for base editing, converting adenine to inosine, or cytosine to uracil, without ever cutting the DNA.
Now — the combination engine. This is where it gets really exciting.
Twenty-two-point-two billion DNA pairs.
Twenty-two-point-two billion RNA pairs.
And forty-four-point-five billion cross-modal DNA-by-RNA combinations.
When we built this, we asked ourselves a pretty radical question:
What if we could evaluate every possible gene pair — before running a single experiment?
That's BiRAGAS.""",

    6: """Okay — so here's what truly sets us apart.
Our causality framework.
Seven phases. Twenty-eight modules. And one goal:
to prove that a gene actually drives disease — not that it just happens to be nearby.
Phase one builds and self-corrects the causal graph.
Phase two — network topology. Three is quality assurance. Four validates the actual mechanisms.
Phase five ranks pharmaceutical targets. Six stratifies patients.
And seven generates the final report with LLM arbitration.
The methods? Rigorous.
Pearl's do-calculus. Five-method Mendelian Randomization — IVW, Egger, Weighted Median, MR-PRESSO, and CAUSE.
Hallucination shielding through RAGAS validation.
And a self-correcting DAG that cleans itself up — removes cycles, connects orphans, normalizes weights.
This isn't correlation anymore.
This... is causation.""",

    7: """Let's talk about the analytics stack — from raw reads all the way to therapeutic insight.
DEG analysis? Full DESeq2 pipeline — seven automated tools. Volcano plots, heatmaps, MA plots — all with proper statistical rigor.
Pathway enrichment runs a five-stage pipeline across KEGG, Reactome, and Gene Ontology.
For single-cell, we handle 10x Genomics data — clustering, annotation, perturbation readouts.
Immune deconvolution? Three methods. xCell with sixty-four cell types, CIBERSORTx for twenty-two immune fractions, and Bisque for reference-based decomposition.
Multi-omics integration across five layers using MOFA-plus.
And GWAS with five-method Mendelian Randomization.
Everything you need. One place.""",

    8: """You know... every analysis tells a story.
And every story deserves a really beautiful visualization.
BiRAGAS generates these automatically — publication-ready — for every single module.
Volcano plots with fold-change thresholds. Heatmaps for expression and synergy. Radar charts for multi-dimensional scoring.
UMAP clusters for single-cell and patient stratification. Manhattan plots for genome-wide significance.
Synergy matrices for gene interaction maps.
All of it — generated automatically.
Ready for your next paper.""",

    9: """From gene — to drug candidate — in a single workflow.
Here's how it works.
Step one: differential expression identifies your candidate targets.
Step two: pathway enrichment reveals the disease biology.
Step three: our twenty-eight-module causality framework validates that these targets truly drive the disease.
And step four: KEGG drug mapping finds existing drugs, clinical candidates, and new opportunities.
For pancreatic cancer, for example, BiRAGAS identifies Erlotinib for EGFR, scoring zero-point-nine-three.
Sotorasib for KRAS at zero-point-nine-two.
Vemurafenib for BRAF at zero-point-nine.
Every candidate comes with its mechanism of action, druggability score, and clinical stage — all in one view.""",

    10: """This part — I'm especially proud of.
Accessibility really matters to us.
So every single tool in BiRAGAS has a Demo button.
You click it — and in under two seconds — you get realistic, publication-quality results.
No login. No upload. No setup. Nothing.
And it works completely offline — right in your browser.
Perfect for presentations, workshops, and grant reviews — when you just need to show someone what this can do.
BRAF guide design, PDAC knockout, cross-modal synergy, causality validation, DEG analysis with volcano plots —
or the full eight-hundred-and-thirty-seven-module pipeline. All... one click.""",

    11: """Now — a quick look under the hood.
Because this is built for scale — and it's built for researchers.
The frontend is a single-page app — clean HTML5 with Chart.js.
Backend runs on FastAPI with all eight hundred and thirty-seven Python modules.
Nine CRISPR engines handle DNA and RNA.
Twenty-eight causality modules span seven phases.
And the compute layer? Sparse matrices — O-of-one per prediction.
Because when you're evaluating billions of combinations... speed matters.
Eighteen engines are loaded and active.
And the whole system runs on an agentic AI architecture — with self-correction, error recovery, and intelligent routing.""",

    12: """So... where does all of this lead?
The future of bioinformatics is unified. It's autonomous. And it's causal.
Every great discovery starts with a question.
BiRAGAS doesn't just help you ask better questions.
It helps you find the answers that matter.
The answers that lead to therapies.
The answers... that lead to cures.
This is BiRAGAS Unified — by Ayass Bioscience.
Thank you so much for your time — and for your commitment to advancing human health.""",
}


async def generate_all():
    for slide_num, text in NARRATIONS.items():
        outpath = os.path.join(OUTDIR, f"slide_{slide_num}.mp3")
        print(f"Generating slide {slide_num}...", end=" ", flush=True)
        communicate = edge_tts.Communicate(text, VOICE, rate=RATE, pitch=PITCH)
        await communicate.save(outpath)
        size = os.path.getsize(outpath)
        print(f"OK ({size // 1024} KB)")

    print("\nAll 12 slides generated!")


asyncio.run(generate_all())
