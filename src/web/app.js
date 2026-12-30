"use strict";

const labels = {
  en: {
    language: "Language", title: "Study from your material",
    subtitle: "Find relevant explanations, make revision notes and practise with your own lecture material.",
    materials: "Study material", upload: "Upload a file", sample: "Use sample notes",
    topic: "Topic or question", placeholder: "e.g. What is interleaving?", run: "Find study material",
    explain: "Draft an AI explanation", privacy: "Files are processed on this computer. The optional AI draft uses a local model.",
    results: "Study workspace", learn: "Learn", revise: "Revise", practice: "Practise", demo: "Sample study notes",
    loading: "Reading material…", generating: "Drafting from matching passages…",
    ready: "{shown} of {total} passages shown", no_evidence: "There was no strong match. Try a term used in the material.",
    draft: "AI draft · Check against the extracts", english_only: "AI drafts currently support English. Your source extracts are available below.",
    unavailable: "The local model is unavailable. You can still use the source extracts below.",
    invalid_draft: "The model did not return a usable cited draft. Use the source extracts below.",
    map: "Source map", selected: "Selected passages", read: "Source excerpt", key: "Key idea",
    check: "Check", answer: "Your answer", correct: "Correct", try_again: "Try again or reveal the answer.",
    reveal: "Reveal answer", no_quiz: "There is no usable practice item in these passages.",
    question_needed: "Enter a specific topic or question for the AI draft.",
    bad_request: "The request could not be read.", unsupported: "Choose a PDF, TXT or MD file.",
    empty_or_large: "Choose a non-empty file up to 4 MB.", no_text: "No selectable text was found. Scanned PDFs need OCR first.",
    encrypted: "Choose an unlocked PDF.", too_many_pages: "Choose a PDF of 50 pages or fewer.",
    utf8: "Save the text document as UTF-8, then upload it again.", invalid_pdf: "The PDF could not be read.",
    invalid_text: "This file does not contain supported plain text.", too_much_text: "Upload a shorter document or a chapter.",
    too_many_passages: "Upload a shorter document or a chapter.", network: "StudyPilot could not reach the local server.",
    page: "page", section: "section",
  },
  zh: {
    language: "语言", title: "用自己的材料学习",
    subtitle: "查找相关讲解，将讲义整理成复习要点，并根据原文做练习。",
    materials: "学习材料", upload: "上传文件", sample: "使用示例笔记",
    topic: "主题或问题", placeholder: "例如：什么是交错练习？", run: "查找学习内容",
    explain: "生成 AI 讲解草稿", privacy: "文件在这台电脑上处理。",
    results: "学习工作区", learn: "学习", revise: "复习", practice: "练习", demo: "学习笔记示例",
    loading: "正在读取材料…", generating: "正在根据匹配段落撰写草稿…",
    ready: "显示 {total} 个段落中的 {shown} 个", no_evidence: "没有找到相关度足够的段落。请尝试使用材料里的术语。",
    draft: "AI 草稿 · 请对照原文", english_only: "AI 草稿目前支持英文。下方可查看相关原文。",
    unavailable: "本地模型暂不可用。你仍可查看下方的原文。",
    invalid_draft: "模型未生成可用的带引用草稿。请查看下方的原文。",
    map: "材料脉络", selected: "匹配段落", read: "查看材料原文", key: "复习要点",
    check: "检查", answer: "输入答案", correct: "回答正确", try_again: "请再试一次，或查看答案。",
    reveal: "查看答案", no_quiz: "这些段落暂时无法生成填空练习。",
    question_needed: "请输入具体的主题或问题，再生成 AI 草稿。",
    bad_request: "无法读取请求。", unsupported: "请选择 PDF、TXT 或 MD 文件。",
    empty_or_large: "请选择不超过 4 MB 的非空文件。", no_text: "没有找到可提取的文字。扫描版 PDF 需要先做 OCR。",
    encrypted: "请选择未加密的 PDF。", too_many_pages: "请选择不超过 50 页的 PDF。",
    utf8: "请将文本文件另存为 UTF-8 后再上传。", invalid_pdf: "无法读取该 PDF。",
    invalid_text: "该文件不是受支持的纯文本文件。", too_much_text: "请上传较短的文档或单个章节。",
    too_many_passages: "请上传较短的文档或单个章节。", network: "无法连接本地 StudyPilot 服务。",
    page: "页", section: "段",
  },
  ms: {
    language: "Bahasa", title: "Belajar daripada bahan anda",
    subtitle: "Cari penerangan yang berkaitan, sediakan nota ulang kaji dan buat latihan berdasarkan bahan kuliah sendiri.",
    materials: "Bahan pembelajaran", upload: "Muat naik fail", sample: "Guna nota contoh",
    topic: "Topik atau soalan", placeholder: "Contoh: Apakah latihan berselang-seli?", run: "Cari bahan pembelajaran",
    explain: "Draf penerangan AI", privacy: "Fail diproses pada komputer ini.",
    results: "Ruang belajar", learn: "Belajar", revise: "Ulang kaji", practice: "Latihan", demo: "Nota belajar contoh",
    loading: "Sedang membaca bahan…", generating: "Sedang menyediakan draf daripada petikan yang sepadan…",
    ready: "{shown} daripada {total} petikan ditunjukkan", no_evidence: "Tiada padanan yang kukuh. Cuba istilah yang digunakan dalam bahan.",
    draft: "Draf AI · Semak dengan petikan asal", english_only: "Draf AI hanya tersedia dalam bahasa Inggeris. Petikan sumber tersedia di bawah.",
    unavailable: "Model setempat tidak tersedia. Anda masih boleh menggunakan petikan di bawah.",
    invalid_draft: "Model gagal menghasilkan draf dengan rujukan yang boleh digunakan. Rujuk petikan di bawah.",
    map: "Peta sumber", selected: "Petikan terpilih", read: "Petikan sumber", key: "Idea utama",
    check: "Semak", answer: "Jawapan anda", correct: "Betul", try_again: "Cuba lagi atau lihat jawapan.",
    reveal: "Lihat jawapan", no_quiz: "Tiada soalan latihan yang sesuai dalam petikan ini.",
    question_needed: "Masukkan topik atau soalan khusus untuk draf AI.",
    bad_request: "Permintaan tidak dapat dibaca.", unsupported: "Pilih fail PDF, TXT atau MD.",
    empty_or_large: "Pilih fail berisi yang tidak melebihi 4 MB.", no_text: "Tiada teks boleh dipilih. Jalankan OCR dahulu untuk PDF imbasan.",
    encrypted: "Pilih PDF yang tidak disulitkan.", too_many_pages: "Pilih PDF yang mempunyai 50 halaman atau kurang.",
    utf8: "Simpan fail teks sebagai UTF-8, kemudian muat naik semula.", invalid_pdf: "PDF tidak dapat dibaca.",
    invalid_text: "Fail ini tidak mengandungi teks biasa yang disokong.", too_much_text: "Muat naik dokumen atau bab yang lebih pendek.",
    too_many_passages: "Muat naik dokumen atau bab yang lebih pendek.", network: "Sambungan ke pelayan StudyPilot setempat gagal.",
    page: "halaman", section: "bahagian",
  },
};

const byId = (id) => document.getElementById(id);
const controls = {
  language: byId("language"), file: byId("file"), topic: byId("topic"),
  results: byId("result"), status: byId("status"), study: byId("study"),
  explain: byId("explain"), sample: byId("sample"), filename: byId("filename"),
};
const state = { language: "en", tab: "learn", file: null, result: null, request: null };

function t(key) {
  return labels[state.language][key] || labels[state.language].bad_request;
}

function element(tag, text, className) {
  const node = document.createElement(tag);
  if (className) node.className = className;
  if (text) node.textContent = text;
  return node;
}

function showStatus(message, error = false) {
  controls.status.textContent = message;
  controls.status.classList.toggle("error", error);
}

function translate() {
  document.documentElement.lang = state.language === "zh" ? "zh-Hans" : state.language;
  for (const node of document.querySelectorAll("[data-label]")) {
    node.textContent = t(node.dataset.label);
  }
  controls.topic.placeholder = t("placeholder");
  controls.filename.textContent = state.file ? state.file.name : t("demo");
  controls.explain.hidden = state.language !== "en";
  document.querySelector(".tabs").ariaLabel = t("results");
}

function citation(passage) {
  const [unit, index] = passage.location.split(" ");
  return `${passage.id} · ${passage.source} · ${t(unit)} ${index}`;
}

function sourceMap(passages) {
  const box = element("section", "", "map");
  box.append(element("h3", t("map")));
  const flow = element("p", "", "map-flow");
  flow.append(element("span", state.file ? state.file.name : t("demo")));
  flow.append(element("b", "→"));
  flow.append(element("span", t("selected")));
  flow.append(element("b", "→"));
  for (const passage of passages) flow.append(element("span", passage.id));
  box.append(flow);
  return box;
}

function excerptCard(passage, revision) {
  const card = element("article", "", "card");
  card.append(element("p", citation(passage), "citation"));
  if (revision) {
    card.append(element("h3", t("key")));
    card.append(element("p", passage.text.split(/(?<=[.!?])\s+|(?<=[。！？])/u)[0]));
    const details = element("details");
    details.append(element("summary", t("read")), element("p", passage.text));
    card.append(details);
  } else {
    card.append(element("p", passage.text));
  }
  return card;
}

function normalized(text) {
  return text.normalize("NFKC").toLowerCase().replace(/[^\p{L}\p{N}]/gu, "");
}

function quizCard(quiz) {
  const card = element("article", "", "card");
  card.append(element("p", citation(quiz.passage), "citation"), element("p", quiz.question));
  const form = element("form", "", "check");
  const input = element("input", "", "answer-input");
  input.placeholder = t("answer");
  input.ariaLabel = t("answer");
  input.required = true;
  const feedback = element("p", "", "feedback");
  feedback.setAttribute("role", "status");
  const check = element("button", t("check"), "secondary");
  check.type = "submit";
  form.append(input, check);
  form.addEventListener("submit", (event) => {
    event.preventDefault();
    const correct = normalized(input.value) === normalized(quiz.answer);
    feedback.textContent = t(correct ? "correct" : "try_again");
    feedback.classList.toggle("error", !correct);
  });
  const reveal = element("details");
  reveal.append(element("summary", t("reveal")), element("p", quiz.answer));
  card.append(form, feedback, reveal);
  return card;
}

function render() {
  controls.results.replaceChildren();
  for (const button of document.querySelectorAll("[data-tab]")) {
    button.setAttribute("aria-pressed", button.dataset.tab === state.tab);
  }
  if (!state.result) return;
  const { passages, quiz, draft, total } = state.result;
  if (state.tab === "learn") {
    if (draft) {
      const box = element("section", "", "draft");
      if (draft.status === "draft") {
        box.append(element("h3", t("draft")), element("p", draft.text),
          element("p", draft.citations.join(" · "), "citation"));
      } else {
        box.append(element("p", draft.text || t(draft.status)));
      }
      controls.results.append(box);
    }
    if (passages.length) controls.results.append(sourceMap(passages));
  }
  if (!passages.length) {
    showStatus(t("no_evidence"));
    return;
  }
  showStatus(t("ready").replace("{shown}", passages.length).replace("{total}", total));
  if (state.tab === "practice") {
    controls.results.append(...(quiz.length ? quiz.map(quizCard) : [element("p", t("no_quiz"))]));
    return;
  }
  controls.results.append(...passages.map((passage) => excerptCard(passage, state.tab === "revise")));
}

function asBase64(file) {
  return new Promise((resolve, reject) => {
    const reader = new FileReader();
    reader.onload = () => resolve(reader.result.split(",", 2)[1]);
    reader.onerror = reject;
    reader.readAsDataURL(file);
  });
}

async function run(generate = false) {
  const topic = controls.topic.value.trim();
  if (generate && !topic) {
    showStatus(t("question_needed"), true);
    controls.topic.focus();
    return;
  }
  state.request?.abort();
  const request = new AbortController();
  state.request = request;
  state.result = null;
  controls.results.replaceChildren();
  controls.study.disabled = true;
  controls.explain.disabled = true;
  controls.results.closest(".output").setAttribute("aria-busy", "true");
  showStatus(t(generate ? "generating" : "loading"));
  try {
    if (state.file?.size > 4 * 1024 * 1024) throw new Error("empty_or_large");
    const file = state.file ? { name: state.file.name, data: await asBase64(state.file) } : null;
    const response = await fetch("/api/study", {
      method: "POST", headers: { "Content-Type": "application/json" }, signal: request.signal,
      body: JSON.stringify({ language: state.language, topic, generate, file }),
    });
    const data = await response.json();
    if (!response.ok) throw new Error(data.error);
    if (state.request !== request) return;
    state.result = data;
    if (generate) state.tab = "learn";
    render();
  } catch (error) {
    if (state.request === request) {
      showStatus(t(error.message in labels[state.language] ? error.message : "network"), true);
    }
  } finally {
    if (state.request === request) {
      controls.study.disabled = false;
      controls.explain.disabled = false;
      controls.results.closest(".output").setAttribute("aria-busy", "false");
    }
  }
}

controls.language.addEventListener("change", () => {
  state.language = controls.language.value;
  if (!state.file) controls.topic.value = "";
  translate();
  run();
});
controls.file.addEventListener("change", () => {
  state.file = controls.file.files[0] || null;
  controls.topic.value = "";
  translate();
  run();
});
controls.sample.addEventListener("click", () => {
  state.file = null;
  controls.file.value = "";
  controls.topic.value = "";
  translate();
  run();
});
byId("query-form").addEventListener("submit", (event) => {
  event.preventDefault();
  run();
});
controls.explain.addEventListener("click", () => run(true));
for (const button of document.querySelectorAll("[data-tab]")) {
  button.addEventListener("click", () => {
    state.tab = button.dataset.tab;
    render();
  });
}
translate();
run();
