const CORPUS_URL = "static/offline-corpus.json";
const LEXICON_URL = "static/concept-lexicon.json";
const STORY_INDEX_URL = "static/story-index.json";
const STORY_DOSSIERS_URL = "static/story-dossiers.json";
const TOPIC_CATALOG_URL = "static/topic-catalog.json";
const RESEARCH_TOPIC_BANK_URL = "static/research-topic-bank.json";
const TAFSIR_SOURCES_URL = "static/tafsir-sources.json";
const TAFSIR_CATALOG_URL = "static/tafsir-catalog.json";
const VERSE_STUDIES_URL = "static/verse-study-annotations.json";
const SCHOLAR_BANK_URL = "static/scholar-bank.json";
const SCHOLAR_LAYER_URL = "static/verse-scholar-layer.json";
const SCHOLAR_PILOT_URL = "static/scholar-pilot.json";
const SCHOLAR_APPLICATION_URL = "static/scholar-application.json";
const VERSE_DOSSIER_URL = "static/verse-dossiers.json";
const STANDARD3_DOSSIER_URL = "static/verse-dossier-extended-fields.json";
const STANDARD3_DOSSIER_URL_2 = "static/verse-dossier-extended-fields-2.json";
const SURAH_DOSSIERS_URL = "static/surah-dossiers.json";
const QURANIC_MORPHOLOGY_URL = "static/quranic-corpus-morphology-0.4.txt";
const NOTEBOOK_KEY = "zehnyar-verse-notebook-v2";
const FIELD_NOTES_KEY = "quran-pazhuheh-field-notes-v1";
const VERSE_PROPOSALS_KEY = "quran-pazhuheh-verse-proposals-v1";
const TOPIC_PROPOSALS_KEY = "quran-pazhuheh-topic-proposals-v1";
const COMMUNITY_CONSENT_KEY = "quran-pazhuheh-community-consent-v1";
const COMMUNITY_CONSENT_VERSION = "2026-10-26-v1";
const COMMUNITY_API_VERSION = 3;
const ADMIN_TOKEN_KEY = "zehnyar-admin-token-session";
const REMOTE_RESEARCH_API = "https://zehnyar-research-api.onrender.com";
const PAGE_SIZE = 12;
const RESEARCH_BANK_PAGE_SIZE = 8;

const $ = (selector) => document.querySelector(selector);
const $$ = (selector) => [...document.querySelectorAll(selector)];
const state = {
  scholarAnchorById: null,
  scholarLayer: null,
  scholarPilot: null,
  scholarPilotData: null,
  scholarApplication: null,
  scholarApplicationMeta: null,
  verseDossiers: null,
  verseDossierMeta: null,
  standard3Dossier: null,
  screen: "search",
  corpus: [],
  translationMeta: null,
  recordById: new Map(),
  rootIndex: null,
  lexicon: null,
  concepts: [],
  network: null,
  networkGraph: null,
  networkGraphLoading: false,
  detailReturnScreen: "results",
  topicCategories: [],
  researchTopicBank: null,
  researchTopicSearch: "",
  researchTopicCategory: "all",
  researchTopicShown: RESEARCH_BANK_PAGE_SIZE,
  topicProposalQueue: loadTopicProposalQueue(),
  communityTopicProposals: [],
  tafsirSources: [],
  tafsirRegistry: [],
  tafsirLoads: new Map(),
  tafsirLoading: null,
  tafsirLoadFailed: false,
  fieldNotes: loadFieldNotes(),
  tafsirCatalog: [],
  verseStudies: {},
  stories: [],
  storyDossiers: {},
  selectedStory: null,
  storyTab: "verses",
  libraryMode: null,
  selectedSurah: null,
  surahDossiers: {},
  surahDossierNotice: "",
  surahTab: "overview",
  query: "",
  concept: null,
  terms: [],
  matches: [],
  shown: PAGE_SIZE,
  filter: "all",
  contextVerseId: null,
  inlineStudy: { verseId: null, tab: "notes" },
  selected: null,
  detailTab: "all",
  searchTranslations: false,
  notebook: loadNotebook(),
  verseProposals: loadVerseProposals(),
  communityConsent: loadCommunityConsent(),
  communityApiSupported: null,
};
let communityApiCheckPromise = null;

function escapeHTML(value = "") {
  return String(value)
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;")
    .replaceAll("'", "&#039;");
}

function communityReportButton(type, targetId, reference) {
  return window.ZehnyarCommunityReport.reportButton(type, targetId, reference);
}

function communityReportMailto(details) {
  return window.ZehnyarCommunityReport.mailto(details);
}

function faNumber(value) {
  return Number(value || 0).toLocaleString("fa-IR");
}

function faDecimal(value, digits = 2) {
  return Number.isFinite(value) ? value.toLocaleString("fa-IR", { minimumFractionDigits: digits, maximumFractionDigits: digits }) : "—";
}

function normalize(value = "") {
  return value
    .replace(/[\u0610-\u061a\u064b-\u065f\u0670\u06d6-\u06ed\u08d4-\u08ff]/g, "")
    .replace(/[ٱأإآ]/g, "ا")
    .replace(/ى/g, "ی")
    .replace(/ي/g, "ی")
    .replace(/ئ/g, "ی")
    .replace(/ؤ/g, "و")
    .replace(/ك/g, "ک")
    .replace(/ة/g, "ه")
    .replace(/[ـ‌]/g, " ")
    .replace(/[^\w\s\u0600-\u06ff]/g, " ")
    .replace(/\s+/g, " ")
    .trim()
    .toLowerCase();
}

function loadNotebook() {
  try {
    const saved = JSON.parse(localStorage.getItem(NOTEBOOK_KEY) || "[]");
    return Array.isArray(saved) ? saved : [];
  } catch {
    return [];
  }
}

function persistNotebook() {
  localStorage.setItem(NOTEBOOK_KEY, JSON.stringify(state.notebook));
}

function loadFieldNotes() {
  try {
    const saved = JSON.parse(localStorage.getItem(FIELD_NOTES_KEY) || "{}");
    return saved && typeof saved === "object" && !Array.isArray(saved) ? saved : {};
  } catch {
    return {};
  }
}

function saveFieldNote(input) {
  const key = `${input.dataset.verseId}:${input.dataset.fieldNote}`;
  state.fieldNotes[key] = input.value.slice(0, 3000);
  localStorage.setItem(FIELD_NOTES_KEY, JSON.stringify(state.fieldNotes));
  const status = input.parentElement.querySelector(".field-note-status");
  if (status) status.textContent = "یادداشت فقط روی همین دستگاه ذخیره شد.";
}

function normalizeRetentionDays(value) {
  const days = Number(value);
  return [30, 90, 365].includes(days) ? days : 30;
}

function isRemoteSubmission(item) {
  return item?.storage === "remote" || Boolean(item?.deletionToken) || (item?.status === "pending" && Boolean(item?.serverId));
}

function isSubmissionExpired(item) {
  if (!isRemoteSubmission(item)) return false;
  if (item?.expiresAt) {
    const expiryText = String(item.expiresAt).includes("T") ? String(item.expiresAt) : `${String(item.expiresAt).replace(" ", "T")}Z`;
    const expiry = Date.parse(expiryText);
    if (Number.isFinite(expiry)) return expiry <= Date.now();
  }
  const submittedAt = Date.parse(item?.submittedAt || "");
  return Number.isFinite(submittedAt) && submittedAt + normalizeRetentionDays(item?.retentionDays) * 86400000 <= Date.now();
}

function loadVerseProposals() {
  try {
    const value = JSON.parse(localStorage.getItem(VERSE_PROPOSALS_KEY) || "[]");
    if (!Array.isArray(value)) return [];
    const proposals = value.filter((item) =>
      item?.verseId && item.kind && item.claim && item.witness && !isSubmissionExpired(item),
    ).map((item) => ({
      ...item,
      storage: isRemoteSubmission(item) && item.deletionToken ? "remote" : "local",
      retentionDays: normalizeRetentionDays(item.retentionDays),
    }));
    try { localStorage.setItem(VERSE_PROPOSALS_KEY, JSON.stringify(proposals)); } catch { /* Keep this session usable if storage is full. */ }
    return proposals;
  } catch { return []; }
}

function persistVerseProposals() {
  localStorage.setItem(VERSE_PROPOSALS_KEY, JSON.stringify(state.verseProposals.filter((item) => item.storage === "local" || item.storage === "remote")));
}

function loadTopicProposalQueue() {
  try {
    const saved = JSON.parse(localStorage.getItem(TOPIC_PROPOSALS_KEY) || "[]");
    if (!Array.isArray(saved)) return [];
    const queue = saved.filter((item) =>
      item?.id && Array.isArray(item.topics) && item.topics.length >= 3 && !isSubmissionExpired(item),
    ).map((item) => {
      const remote = isRemoteSubmission(item);
      return {
        ...item,
        storage: remote ? "remote" : "local",
        retentionDays: normalizeRetentionDays(item.retentionDays),
      };
    });
    try { localStorage.setItem(TOPIC_PROPOSALS_KEY, JSON.stringify(queue)); } catch { /* Keep this session usable if storage is full. */ }
    return queue;
  } catch { return []; }
}

function persistTopicProposalQueue() {
  localStorage.setItem(TOPIC_PROPOSALS_KEY, JSON.stringify(state.topicProposalQueue));
}

function loadCommunityConsent() {
  try {
    return localStorage.getItem(COMMUNITY_CONSENT_KEY) === COMMUNITY_CONSENT_VERSION;
  } catch {
    return false;
  }
}

function updateCommunityConsentUI() {
  const checkbox = $("#privacy-community-consent");
  const status = $("#privacy-consent-status");
  if (checkbox) checkbox.checked = state.communityConsent;
  if (status) {
    status.textContent = !state.communityConsent
      ? "دریافت و ارسال خودکار پیشنهادهای جامعه خاموش است؛ جست‌وجو و مطالعهٔ اصلی محلی است. حذفِ دستیِ پیشنهادِ رسیده، فقط با انتخاب شما یک درخواست می‌فرستد."
      : state.communityApiSupported === false
        ? "رضایت شما ذخیره است، اما نسخهٔ سازگارِ خدمتِ مشارکت تأیید نشد؛ متنِ پیشنهاد ارسال نشده و پیش‌نویس‌های محلی می‌مانند."
        : state.communityApiSupported === true
          ? "خدمتِ مشارکتِ سازگار تأیید شد؛ دریافتِ پیشنهادهای عمومی و ارسالِ پیشنهادهای دارای رضایت فعال است."
          : "رضایت شما ذخیره است؛ پیش از نخستین درخواستِ مشارکت در این نشست، نسخهٔ خدمت بررسی می‌شود و تا تأیید آن متنِ پیشنهادی فرستاده نخواهد شد.";
  }
}

function setCommunityConsent(enabled) {
  state.communityConsent = Boolean(enabled);
  try {
    if (state.communityConsent) localStorage.setItem(COMMUNITY_CONSENT_KEY, COMMUNITY_CONSENT_VERSION);
    else localStorage.removeItem(COMMUNITY_CONSENT_KEY);
  } catch {
    // The direct checkbox action still applies for this open session.
  }

  if (!state.communityConsent) {
    // Revoke authorization for queued drafts that have not reached the server.
    state.topicProposalQueue.forEach((item) => {
      if (item.storage !== "remote") delete item.consentVersion;
    });
    persistTopicProposalQueue();
    state.verseProposals.forEach((item) => {
      if (item.storage === "local") delete item.consentVersion;
    });
    persistVerseProposals();
  }

  updateCommunityConsentUI();
  renderLocalTopicSubmissions();
  refreshVisibleProposalUI();
  if (!state.communityConsent) return;
  void refreshPublicProposals();
  void syncTopicProposalQueue();
  void refreshApprovedTopicProposals();
}

function topicProposalApiUrl(path) {
  // The bundled Android WebView has an appassets origin rather than the API's
  // origin. Render is the API service declared in quran/render.yaml; normal
  // same-origin deployments and the Arena preview use their own /api routes.
  const bundledOrStatic = location.hostname === "appassets.androidplatform.net" || location.hostname.endsWith(".github.io");
  const base = bundledOrStatic ? REMOTE_RESEARCH_API : location.origin;
  return `${base}/api/${String(path).replace(/^\/+/, "")}`;
}

async function ensureCommunityApiContract({ requireConsent = true } = {}) {
  if (requireConsent && !state.communityConsent) {
    throw new Error("برای استفاده از خدمتِ مشارکت، ابتدا رضایت آنلاین را روشن کنید.");
  }
  if (state.communityApiSupported === true) return;
  if (communityApiCheckPromise) return communityApiCheckPromise;

  communityApiCheckPromise = (async () => {
    const response = await fetch(topicProposalApiUrl("health"), { cache: "no-store" });
    if (!response.ok) throw new Error("نسخهٔ سازگارِ خدمتِ مشارکت در دسترس نیست؛ متنِ پیشنهاد ارسال نشد.");
    const payload = await response.json();
    if (Number(payload.community_api_version) !== COMMUNITY_API_VERSION) {
      throw new Error("خدمتِ مشارکت هنوز از نگهداری و حذفِ انتخابی پشتیبانی نمی‌کند؛ متنِ پیشنهاد ارسال نشد.");
    }
    state.communityApiSupported = true;
    updateCommunityConsentUI();
    return payload;
  })();

  try {
    return await communityApiCheckPromise;
  } catch (error) {
    state.communityApiSupported = false;
    updateCommunityConsentUI();
    if (error instanceof TypeError) {
      throw new Error("خدمتِ مشارکت آنلاین در دسترس نیست؛ متنِ پیشنهاد ارسال نشده و پیش‌نویس روی همین دستگاه می‌ماند.");
    }
    throw error;
  } finally {
    communityApiCheckPromise = null;
  }
}

async function refreshPublicProposals() {
  if (!state.communityConsent) return;
  try {
    await ensureCommunityApiContract();
    if (!state.communityConsent) return;
    const consentedDrafts = state.verseProposals.filter((item) =>
      item.storage === "local" && item.consentVersion === COMMUNITY_CONSENT_VERSION,
    );
    for (const item of consentedDrafts) {
      if (!state.communityConsent) return;
      try { await transmitVerseProposal(item); } catch { /* Keep a consented draft locally until its retry succeeds. */ }
    }
    if (!state.communityConsent) return;
    const response = await fetch(topicProposalApiUrl("proposals"), { cache: "no-store" });
    if (!response.ok) return;
    const payload = await response.json();
    const serverItems = payload.proposals || [];
    const serverById = new Map(serverItems.map((item) => [item.id, item]));
    const personal = state.verseProposals
      .filter((item) => item.storage === "local" || item.storage === "remote")
      .map((item) => item.storage === "remote" && serverById.has(item.serverId)
        ? { ...item, serverStatus: "approved" }
        : item);
    const ownedServerIds = new Set(personal.filter((item) => item.storage === "remote").map((item) => item.serverId));
    const published = serverItems
      .filter((item) => !ownedServerIds.has(item.id))
      .map((item) => ({ ...item, verseId: item.verse_id, researchField: item.research_field || "", storage: "public" }));
    state.verseProposals = [...published, ...personal];
    persistVerseProposals();
    rerenderProposalScreen();
    updateLocalVerseProposalActions();
  } catch { /* Local readers retain their notes and drafts if the API is offline. */ }
}

function isSaved(verse) {
  return state.notebook.some((item) => item.id === verse.id);
}

function saveCurrentVerse() {
  const verse = state.selected;
  if (!verse) return;
  const index = state.notebook.findIndex((item) => item.id === verse.id);
  if (index >= 0) {
    state.notebook.splice(index, 1);
  } else {
    state.notebook.unshift({
      id: verse.id,
      query: state.query,
      reference: verse.reference,
      arabic: verse.arabic,
      persian: verse.persian,
      note: "",
      savedAt: new Date().toISOString(),
    });
  }
  persistNotebook();
  updateSaveButton();
}

function updateSaveButton() {
  const button = $("#save-verse");
  const saved = state.selected && isSaved(state.selected);
  button.textContent = saved ? "در دفتر ✓" : "ذخیره در دفتر";
  button.classList.toggle("saved", Boolean(saved));
}

function recordFromTuple(tuple) {
  const [surah, ayah, arabic, persian, surahName, revelation] = tuple;
  return {
    id: `${surah}:${ayah}`,
    surah,
    ayah,
    arabic,
    persian,
    surahName,
    revelation,
    reference: `${surahName} ${surah}:${ayah}`,
    arabicNormalized: normalize(arabic),
    persianNormalized: normalize(persian),
  };
}

async function loadScholarLayer() {
  try {
    const [bankResponse, layerResponse, pilotResponse, applicationResponse, dossierResponse, standard3Response, standard3Response2] = await Promise.all([
      fetch(SCHOLAR_BANK_URL), fetch(SCHOLAR_LAYER_URL), fetch(SCHOLAR_PILOT_URL), fetch(SCHOLAR_APPLICATION_URL), fetch(VERSE_DOSSIER_URL), fetch(STANDARD3_DOSSIER_URL), fetch(STANDARD3_DOSSIER_URL_2),
    ]);
    if (standard3Response.ok) {
      state.standard3Dossier = await standard3Response.json();
      if (standard3Response2.ok) {
        // هر دو شاردِ پرونده‌های افزوده خوانده می‌شوند؛ آیاتِ سوره‌های ۴۰ به بعد در شارد دوم‌اند.
        const shard2 = await standard3Response2.json();
        state.standard3Dossier.verses = { ...(state.standard3Dossier.verses || {}), ...(shard2.verses || {}) };
      }
    }
    if (!bankResponse.ok || !layerResponse.ok) return;
    const bank = await bankResponse.json();
    const layer = await layerResponse.json();
    state.scholarAnchorById = new Map((bank.anchors || []).map((anchor) => [anchor.id, anchor]));
    state.scholarLayer = layer.anchors || {};
    state.scholarPilot = new Set(layer.pilot || []);
    if (pilotResponse.ok) {
      state.scholarPilotData = (await pilotResponse.json()).verses || {};
    }
    if (applicationResponse.ok) {
      const application = await applicationResponse.json();
      state.scholarApplication = application.verses || {};
      state.scholarApplicationMeta = {
        batches: application.batches || [],
        method: application.method || null,
      };
    }
    if (dossierResponse.ok) {
      const dossier = await dossierResponse.json();
      state.verseDossiers = dossier.verses || {};
      state.verseDossierMeta = {
        version: dossier.version || null,
        batches: dossier.batches || [],
        method: dossier.editorialMethod || "",
        notice: dossier.notice || "",
        sourceSnapshots: dossier.sourceSnapshots || {},
      };
    }
  } catch (error) {
    // لایهٔ پژوهشی اختیاری است؛ نبودِ آن نباید مطالعهٔ آیه را متوقف کند.
    state.scholarAnchorById = null;
  }
}

// The study layer is split into one file per surah (static/verse-study/NNN.json);
// the manifest at VERSE_STUDIES_URL lists the shards. Older single-file payloads
// that carry `verses` directly are still accepted.
async function loadVerseStudies(manifestResponse) {
  const manifest = await manifestResponse.json();
  if (manifest.verses) return manifest.verses;
  const shards = await Promise.all((manifest.shards || []).map(async (path) => {
    const response = await fetch(path);
    if (!response.ok) throw new Error("متنِ قرآن یا فهرستِ پژوهش در دسترس نیست؛ دوباره تلاش کنید.");
    return response.json();
  }));
  const verses = {};
  for (const shard of shards) Object.assign(verses, shard.verses || {});
  return verses;
}

async function loadData() {
  const [corpusResponse, lexiconResponse, storyResponse, storyDossiersResponse, catalogResponse, topicBankResponse, tafsirRegistryResponse, tafsirCatalogResponse, studiesResponse, surahDossiersResponse, morphologyResponse] = await Promise.all([
    fetch(CORPUS_URL), fetch(LEXICON_URL), fetch(STORY_INDEX_URL), fetch(STORY_DOSSIERS_URL), fetch(TOPIC_CATALOG_URL), fetch(RESEARCH_TOPIC_BANK_URL), fetch(TAFSIR_SOURCES_URL), fetch(TAFSIR_CATALOG_URL), fetch(VERSE_STUDIES_URL), fetch(SURAH_DOSSIERS_URL), fetch(QURANIC_MORPHOLOGY_URL),
  ]);
  if (!corpusResponse.ok || !lexiconResponse.ok || !storyResponse.ok || !storyDossiersResponse.ok || !catalogResponse.ok || !topicBankResponse.ok || !tafsirRegistryResponse.ok || !tafsirCatalogResponse.ok || !studiesResponse.ok || !surahDossiersResponse.ok || !morphologyResponse.ok) {
    throw new Error("متنِ قرآن، نمایهٔ ریشه‌ها یا فهرستِ پژوهش در دسترس نیست؛ دوباره تلاش کنید.");
  }
  const corpus = await corpusResponse.json();
  state.translationMeta = corpus.translation || null;
  state.lexicon = await lexiconResponse.json();
  const catalog = await catalogResponse.json();
  state.researchTopicBank = await topicBankResponse.json();
  const tafsirRegistry = await tafsirRegistryResponse.json();
  const tafsirCatalog = await tafsirCatalogResponse.json();
  state.tafsirCatalog = tafsirCatalog.collections || [];
  state.verseStudies = await loadVerseStudies(studiesResponse);
  state.concepts = [...(state.lexicon.concepts || []), ...(catalog.concepts || [])];
  state.topicCategories = catalog.categories || [];
  state.stories = (await storyResponse.json()).stories || [];
  state.storyDossiers = (await storyDossiersResponse.json()).dossiers || {};
  const surahDossierPayload = await surahDossiersResponse.json();
  state.surahDossiers = surahDossierPayload.surahs || {};
  state.surahDossierNotice = surahDossierPayload.notice || "";
  state.tafsirRegistry = tafsirRegistry.sources || [];
  renderTafsirSourceDirectory();
  const tafsirResults = await Promise.allSettled(state.tafsirRegistry.filter((source) => source.preload !== false).map(loadTafsirSource));
  state.tafsirSources = tafsirResults.filter((result) => result.status === "fulfilled").map((result) => result.value);
  state.corpus = corpus.verses.map(recordFromTuple);
  state.recordById = new Map(state.corpus.map((record) => [record.id, record]));
  state.rootIndex = window.QuranRootSearch.buildIndex(await morphologyResponse.text(), state.corpus, normalize);
  $("#result-corpus").textContent = `${faNumber(state.corpus.length)} آیه`;
  await loadScholarLayer();
  await refreshPublicProposals();
  renderStarters();
  renderNetworkSuggestions();
  renderResearchTopicBank();
  renderLocalTopicSubmissions();
  void syncTopicProposalQueue();
  void refreshApprovedTopicProposals();
  if (state.screen === "network" && state.network?.query) openNetwork(state.network.query, false);
}

function loadTafsirSource(source) {
  if (state.tafsirLoads.has(source.id)) return state.tafsirLoads.get(source.id);
  const request = fetch(source.file).then((response) => {
    if (!response.ok) throw new Error(`بارگیری ${source.title} ناموفق بود.`);
    return response.json();
  }).then((payload) => ({
    ...source,
    verses: payload.verses || {},
    contents: payload.contents || {},
    ayahMapping: payload.ayahMapping || {},
    edition: payload.edition || {},
  })).catch((error) => {
    state.tafsirLoads.delete(source.id);
    throw error;
  });
  state.tafsirLoads.set(source.id, request);
  return request;
}

async function loadDeferredTafsir(sourceId) {
  const source = state.tafsirRegistry.find((item) => item.id === sourceId && item.preload === false);
  if (!source || state.tafsirSources.some((loaded) => loaded.id === sourceId) || state.tafsirLoading) return;
  state.tafsirLoading = sourceId;
  state.tafsirLoadFailed = false;
  renderDetailPanel();
  try {
    const loaded = await loadTafsirSource(source);
    // Keep only one large comparison text in memory at a time on mobile.
    state.tafsirSources = [...state.tafsirSources.filter((item) => item.preload !== false), loaded];
  } catch {
    state.tafsirLoadFailed = true;
  } finally {
    state.tafsirLoads.delete(sourceId);
    state.tafsirLoading = null;
  }
  if (state.detailTab === "tafsir") renderDetailPanel();
}

function renderStarters() {
  // صفحهٔ نخست عمداً ساده است؛ نقشهٔ کامل موضوعات از دکمهٔ جداگانه باز می‌شود.
  const list = $("#starter-list");
  if (!list) return;
  list.innerHTML = "";
}

function researchBankTopics() {
  const bank = state.researchTopicBank || {};
  const currentTopics = (bank.todayTopics || []).map((item) => ({ ...item, category: "current", sourceType: "today" }));
  const baseTopics = bank.topics || [];
  const known = new Set([...baseTopics, ...currentTopics].map((item) => normalize(item.title)));
  const communityTopics = state.communityTopicProposals
    .filter((item) => !known.has(normalize(item.title)))
    .map((item) => ({ ...item, sourceType: "community" }));
  // Put today's problem-led prompts first; the full file remains unbounded and
  // the interface paginates presentation only, never the underlying bank.
  return [...currentTopics, ...baseTopics, ...communityTopics];
}

function renderResearchDesignPrompts() {
  const host = $("#topic-design-prompts");
  const prompts = state.researchTopicBank?.reflectionPrompts || [];
  if (!host) return;
  host.innerHTML = prompts.map((prompt, index) => `<article><span>${faNumber(index + 1)}</span><p>${escapeHTML(prompt)}</p></article>`).join("");
}

function renderResearchBankSources() {
  const host = $("#research-bank-source-list");
  if (!host) return;
  const sources = state.researchTopicBank?.researchSources || [];
  const groups = new Map();
  for (const source of sources) {
    const language = source.language || "سایر منابع";
    if (!groups.has(language)) groups.set(language, []);
    groups.get(language).push(source);
  }
  host.innerHTML = [...groups.entries()].map(([language, items]) => `<section class="research-source-group"><h4>${escapeHTML(language)}</h4><ul>${items.map((source) => {
    const url = String(source.url || "");
    const safeUrl = /^https:\/\/[a-z0-9.-]+(?:\/|$)/i.test(url) ? url : "";
    const title = escapeHTML(source.title || "نشریهٔ پژوهشی");
    const link = safeUrl ? `<a href="${escapeHTML(safeUrl)}" target="_blank" rel="noopener noreferrer">${title} ↗</a>` : `<b>${title}</b>`;
    return `<li>${link}${source.publisher ? `<small>${escapeHTML(source.publisher)}</small>` : ""}</li>`;
  }).join("")}</ul></section>`).join("");
}

function renderResearchTopicBank() {
  const bank = state.researchTopicBank;
  const list = $("#research-topic-list");
  const categorySelect = $("#research-topic-category");
  if (!bank || !list || !categorySelect) return;
  const categories = [...(bank.categories || [])];
  if ((bank.todayTopics || []).length) categories.push({ id: "current", title: `مسائلِ امروز · ${faNumber(bank.todayTopics.length)}` });
  if (state.communityTopicProposals.length) categories.push({ id: "community", title: "پیشنهادهای تأییدشدهٔ کاربران" });
  const selectedCategory = state.researchTopicCategory;
  categorySelect.innerHTML = '<option value="all">همهٔ محورها</option>' + categories.map((category) => `<option value="${escapeHTML(category.id)}">${escapeHTML(category.title)}</option>`).join("");
  state.researchTopicCategory = categories.some((category) => category.id === selectedCategory) || selectedCategory === "all" ? selectedCategory : "all";
  categorySelect.value = state.researchTopicCategory;
  const query = normalize(state.researchTopicSearch);
  const categoryById = new Map(categories.map((category) => [category.id, category.title]));
  const allTopics = researchBankTopics();
  const filtered = allTopics.filter((topic) => {
    if (state.researchTopicCategory !== "all" && topic.category !== state.researchTopicCategory) return false;
    const searchableText = [topic.title, topic.titleAr, topic.titleEn, topic.question, topic.approach, topic.theme, ...(topic.keywords || []), ...(topic.anchors || []), categoryById.get(topic.category)].filter(Boolean).join(" ");
    return !query || normalize(searchableText).includes(query);
  });
  const coreCount = (bank.topics || []).length;
  const currentCount = (bank.todayTopics || []).length;
  $("#research-topic-count").textContent = `${faNumber(filtered.length)} عنوانِ منطبق · ${faNumber(coreCount)} عنوان در ${faNumber((bank.categories || []).length)} محور${currentCount ? ` · ${faNumber(currentCount)} پرسشِ امروز` : ""}`;
  const totalBadge = $("#research-bank-total");
  if (totalBadge) totalBadge.textContent = `${faNumber(coreCount)} عنوان پژوهشی`;
  const homeCount = $("#research-bank-shortcut-count");
  if (homeCount) homeCount.textContent = `${faNumber(coreCount)} عنوان · ${faNumber((bank.categories || []).length)} محور`;
  renderResearchDesignPrompts();
  renderResearchBankSources();
  const loadMore = $("#research-topic-load-more");
  if (!filtered.length) {
    list.innerHTML = '<div class="empty-state"><b>موضوعی با این عبارت پیدا نشد.</b><span>عبارتِ کوتاه‌تری را به فارسی، عربی یا انگلیسی امتحان کنید.</span></div>';
    if (loadMore) loadMore.hidden = true;
    return;
  }
  const visible = filtered.slice(0, state.researchTopicShown);
  list.innerHTML = visible.map((topic) => {
    const sourceIndex = (bank.topics || []).findIndex((item) => item.id === topic.id);
    const isToday = topic.sourceType === "today";
    const number = sourceIndex >= 0 ? faNumber(sourceIndex + 1) : isToday ? "امروز" : "کاربر";
    const category = isToday ? topic.theme : categoryById.get(topic.category) || "پیشنهادِ تأییدشده";
    const anchors = (topic.anchors || []).length ? `<p class="research-topic-anchors"><b>سرنخِ متنی برای آغاز</b>${topic.anchors.map(escapeHTML).join(" · ")}</p>` : "";
    const alternateTitles = topic.titleAr || topic.titleEn ? `<div class="research-topic-alternate-titles">${topic.titleAr ? `<p lang="ar" dir="rtl"><b>العربية</b>${escapeHTML(topic.titleAr)}</p>` : ""}${topic.titleEn ? `<p lang="en" dir="ltr"><b>English</b>${escapeHTML(topic.titleEn)}</p>` : ""}</div>` : "";
    const cardClass = `research-topic-card${isToday ? " is-today" : topic.sourceType === "community" ? " is-community" : ""}`;
    const reportButton = topic.sourceType === "community" && topic.communityProposalId
      ? communityReportButton("topic", `${topic.communityProposalId}:${topic.communityTopicIndex}`, topic.title)
      : "";
    return `<article class="${cardClass}"><header><span class="research-topic-number">${number}</span><span class="research-topic-category">${escapeHTML(category)}</span></header><h3>${escapeHTML(topic.title)}</h3><details class="research-topic-details"><summary>پرسش و مسیرِ پژوهش</summary><div>${alternateTitles}<p><b>${isToday ? "پرسشِ مسئلهٔ امروز" : "پرسشِ آغازین"}</b>${escapeHTML(topic.question || "پیشنهادِ تأییدشدهٔ کاربر؛ آن را به پرسشی محدود و آزمون‌پذیر تبدیل کنید.")}</p><p><b>راهِ پژوهش</b>${escapeHTML(topic.approach || "پیشینه، روش و شاهدِ رقیب را پیش از نتیجه‌گیری روشن کنید.")}</p>${anchors}</div></details><button type="button" data-topic-suggestion="${escapeHTML(topic.id)}">شروع با این ایده</button>${reportButton}</article>`;
  }).join("");
  if (loadMore) {
    const remaining = filtered.length - visible.length;
    loadMore.hidden = remaining <= 0;
    loadMore.textContent = remaining > 0 ? `نمایشِ ${faNumber(Math.min(RESEARCH_BANK_PAGE_SIZE, remaining))} موضوعِ دیگر` : "";
  }
}

function renderLocalTopicSubmissions() {
  const host = $("#local-topic-submissions");
  if (!host) return;
  if (!state.topicProposalQueue.length) {
    host.innerHTML = '<p>هنوز پیشنهادی ثبت نکرده‌اید.</p>';
    return;
  }
  host.innerHTML = state.topicProposalQueue.slice(0, 10).map((proposal) => {
    const sentToServer = proposal.storage === "remote";
    const hasDeleteToken = Boolean(proposal.deletionToken);
    const status = sentToServer && !hasDeleteToken
      ? "به سرور ارسال شده؛ برای حذفِ امن باید کلیدِ حذف را با همگام‌سازی دوباره دریافت کنید"
      : sentToServer
        ? proposal.status === "approved"
          ? "به سرور ارسال شده و تأیید شده؛ اگر عمومی باشد، دیگران هم می‌بینند"
          : proposal.status === "rejected"
            ? "به سرور ارسال شده؛ وضعیتِ بازبینی ردشده است"
            : "به سرور ارسال شده؛ پس از بازبینی ممکن است عمومی شود"
        : proposal.consentVersion === COMMUNITY_CONSENT_VERSION
          ? "در انتظار ارسال؛ رضایت آنلاین ثبت شده"
          : "فقط روی همین دستگاه ذخیره شده";
    const sendButton = (!sentToServer || !hasDeleteToken) && state.communityConsent
      ? `<button type="button" data-send-local-topic="${escapeHTML(proposal.id)}">${sentToServer ? "همگام‌سازیِ امنِ کلید حذف" : "ارسالِ این پیشنهاد برای بازبینی"}</button>`
      : "";
    const retention = sentToServer
      ? `<small>مدت انتخابی: ${faNumber(normalizeRetentionDays(proposal.retentionDays))} روز؛ حذف خودکار از پایگاه پیشنهادها پس از پایان همین مهلت.</small>`
      : `<small>اگر ارسال شود، مدت انتخابی برای نگهداری: ${faNumber(normalizeRetentionDays(proposal.retentionDays))} روز.</small>`;
    const deletionLabel = sentToServer
      ? hasDeleteToken ? "حذف از سرور و این دستگاه" : "کلید حذف در دسترس نیست؛ همگام‌سازی کنید"
      : "حذفِ نسخهٔ محلی";
    return `<article class="local-topic-submission"><small>${escapeHTML(new Date(proposal.submittedAt).toLocaleString("fa-IR"))} · ${escapeHTML(status)}</small>${retention}<ol>${proposal.topics.map((topic) => `<li>${escapeHTML(topic)}</li>`).join("")}</ol>${sendButton}<button type="button" data-delete-local-topic="${escapeHTML(proposal.id)}" ${sentToServer && !hasDeleteToken ? "disabled" : ""}>${deletionLabel}</button><output class="topic-submission-status" aria-live="polite"></output></article>`;
  }).join("");
}

function openResearchBank(shouldNavigate = true) {
  renderResearchTopicBank();
  renderLocalTopicSubmissions();
  if (shouldNavigate) navigate("research-bank");
  else showScreen("research-bank");
  void syncTopicProposalQueue();
  void refreshApprovedTopicProposals();
}

function addResearchTopicInput(value = "") {
  const host = $("#research-topic-inputs");
  if (!host) return null;
  const inputs = host.querySelectorAll('textarea[name="topic"]');
  if (inputs.length >= 10) return null;
  const number = inputs.length + 1;
  const label = document.createElement("label");
  label.className = "research-topic-input-extra";
  const head = document.createElement("div");
  head.className = "topic-input-head";
  const title = document.createElement("b");
  title.dataset.topicLabel = "true";
  title.textContent = `موضوعِ پیشنهادیِ ${faNumber(number)}`;
  const remove = document.createElement("button");
  remove.type = "button";
  remove.dataset.removeTopicInput = "true";
  remove.textContent = "حذفِ این ردیف";
  head.append(title, remove);
  const textarea = document.createElement("textarea");
  textarea.name = "topic";
  textarea.rows = 2;
  textarea.minLength = 12;
  textarea.maxLength = 500;
  textarea.value = value;
  textarea.placeholder = "موضوعی روشن و مستقل بنویسید";
  label.append(head, textarea);
  host.append(label);
  updateResearchTopicInputLabels();
  textarea.focus();
  return textarea;
}

function updateResearchTopicInputLabels() {
  const host = $("#research-topic-inputs");
  if (!host) return;
  const labels = [...host.querySelectorAll('textarea[name="topic"]')];
  labels.forEach((textarea, index) => {
    const title = textarea.closest("label")?.querySelector("[data-topic-label]");
    if (title) title.textContent = `موضوعِ پیشنهادیِ ${faNumber(index + 1)}`;
  });
  const addButton = $("#add-research-topic");
  if (addButton) addButton.disabled = labels.length >= 10;
}

function storeTopicSubmissionLocally(submission) {
  state.topicProposalQueue.unshift(submission);
  persistTopicProposalQueue();
  renderLocalTopicSubmissions();
}

async function deleteServerSubmission(resource, deletionToken) {
  if (!deletionToken) throw new Error("کلید حذفِ امن برای این پیشنهاد روی دستگاه پیدا نشد.");
  await ensureCommunityApiContract({ requireConsent: false });
  const response = await fetch(topicProposalApiUrl(resource), {
    method: "DELETE",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ deletion_token: deletionToken }),
  });
  if (!response.ok) throw new Error("حذف از سرور انجام نشد؛ اتصال را بررسی و دوباره تلاش کنید.");
}

async function transmitTopicSubmission(submission) {
  if (!state.communityConsent || submission.consentVersion !== COMMUNITY_CONSENT_VERSION) {
    throw new Error("برای ارسال آنلاین، ابتدا رضایتِ مشارکت را در سیاست حریم خصوصی روشن کنید.");
  }
  await ensureCommunityApiContract();
  if (!state.communityConsent || submission.consentVersion !== COMMUNITY_CONSENT_VERSION) {
    throw new Error("رضایتِ مشارکت لغو شد؛ پیشنهاد فقط روی همین دستگاه باقی ماند.");
  }
  const response = await fetch(topicProposalApiUrl("topic-proposals"), {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      submission_id: submission.id,
      topics: submission.topics,
      retention_days: normalizeRetentionDays(submission.retentionDays),
    }),
  });
  const payload = await response.json().catch(() => ({}));
  if (!response.ok) throw new Error("ارسالِ پیشنهاد برای بازبینی انجام نشد.");
  submission.status = payload.status || "pending";
  submission.storage = "remote";
  submission.serverId = payload.id;
  submission.deletionToken = payload.deletion_token;
  submission.retentionDays = normalizeRetentionDays(payload.retention_days);
  submission.expiresAt = payload.expires_at;
  submission.syncedAt = new Date().toISOString();
  persistTopicProposalQueue();
  renderLocalTopicSubmissions();
  return payload;
}

async function syncTopicProposalQueue() {
  if (!state.communityConsent || !navigator.onLine) return;
  try {
    await ensureCommunityApiContract();
  } catch {
    return;
  }
  if (!state.communityConsent) return;
  for (const submission of state.topicProposalQueue.filter((item) =>
    (item.storage !== "remote" || !item.deletionToken) && item.consentVersion === COMMUNITY_CONSENT_VERSION,
  )) {
    try {
      await transmitTopicSubmission(submission);
    } catch {
      // Keep explicitly consented submissions locally and retry after a later connection.
      break;
    }
  }
}

async function sendLocalTopicSubmission(id) {
  if (!state.communityConsent) {
    $("#research-topic-proposal-status").textContent = "برای ارسال، ابتدا رضایتِ مشارکت را در سیاست حریم خصوصی روشن کنید.";
    return;
  }
  const submission = state.topicProposalQueue.find((item) =>
    item.id === id && (item.storage !== "remote" || !item.deletionToken),
  );
  if (!submission) return;
  submission.consentVersion = COMMUNITY_CONSENT_VERSION;
  persistTopicProposalQueue();
  try {
    const payload = await transmitTopicSubmission(submission);
    $("#research-topic-proposal-status").textContent = payload.message || "پیشنهاد برای بازبینی ثبت شد.";
  } catch (error) {
    $("#research-topic-proposal-status").textContent = `${error?.message || "ارسال انجام نشد."} پیشنهاد روی همین دستگاه باقی ماند.`;
  }
}

async function deleteLocalTopicSubmission(id, button) {
  const proposal = state.topicProposalQueue.find((item) => item.id === id);
  if (!proposal) return;
  const card = button?.closest(".local-topic-submission");
  const report = (message) => {
    if (card?.querySelector(".topic-submission-status")) card.querySelector(".topic-submission-status").textContent = message;
    else $("#research-topic-proposal-status").textContent = message;
  };
  const sentToServer = proposal.storage === "remote";
  if (sentToServer && !proposal.deletionToken) {
    report("کلیدِ امنِ حذف در این دستگاه نیست؛ اتصال و رضایت آنلاین را فعال کنید و کلید را همگام‌سازی کنید.");
    return;
  }
  if (sentToServer) {
    if (button) button.disabled = true;
    report("در حال حذف پیشنهاد از سرور و این دستگاه…");
    try {
      await deleteServerSubmission("topic-proposals/submissions", proposal.deletionToken);
    } catch (error) {
      report(error?.message || "حذف از سرور انجام نشد؛ کلید حذف روی همین دستگاه حفظ شد.");
      if (button) button.disabled = false;
      return;
    }
  }
  state.topicProposalQueue = state.topicProposalQueue.filter((item) => item.id !== id);
  persistTopicProposalQueue();
  renderLocalTopicSubmissions();
  $("#research-topic-proposal-status").textContent = sentToServer
    ? "پیشنهاد از سرور و این دستگاه حذف شد."
    : "نسخهٔ محلیِ پیشنهاد حذف شد.";
}

async function refreshApprovedTopicProposals() {
  if (!state.communityConsent) return;
  try {
    await ensureCommunityApiContract();
    if (!state.communityConsent) return;
    const response = await fetch(topicProposalApiUrl("topic-proposals"), { cache: "no-store" });
    if (!response.ok) return;
    const payload = await response.json();
    const bank = state.researchTopicBank || {};
    const known = new Set([...(bank.topics || []), ...(bank.todayTopics || [])].map((item) => normalize(item.title)));
    state.communityTopicProposals = (payload.proposals || []).flatMap((proposal) => (proposal.topics || []).map((title, index) => ({
      id: `community-${proposal.id}-${index}`,
      communityProposalId: proposal.id,
      communityTopicIndex: index,
      category: "community",
      title,
      question: "پیشنهادِ تأییدشدهٔ یک کاربر؛ صورت‌بندیِ پژوهش را با پیشینه و منابع بسنجید.",
      approach: "دامنه و روش را روشن کنید و پیش از اجرا، نوآوری و امکان‌پذیری را بررسی کنید.",
    }))).filter((topic) => {
      const key = normalize(topic.title);
      if (!key || known.has(key)) return false;
      known.add(key);
      return true;
    });
    renderResearchTopicBank();
  } catch { /* The open bundled bank and today's prompts remain available offline. */ }
}

function addBankTopicToProposal(topicId) {
  const topic = researchBankTopics().find((item) => item.id === topicId);
  if (!topic) return;
  const host = $("#research-topic-inputs");
  const fields = [...host.querySelectorAll('textarea[name="topic"]')];
  if (fields.some((field) => normalize(field.value) === normalize(topic.title))) {
    $("#research-topic-proposal-status").textContent = "این عنوان از قبل در پیشنهادهای شما هست.";
    $("#topic-proposal-title").scrollIntoView({ behavior: "smooth", block: "center" });
    return;
  }
  let target = fields.find((field) => !field.value.trim());
  if (!target) target = addResearchTopicInput();
  if (!target) {
    $("#research-topic-proposal-status").textContent = "حداکثر ده موضوع در هر نوبت ثبت می‌شود.";
    return;
  }
  target.value = topic.title;
  target.focus();
  $("#research-topic-proposal-status").textContent = "عنوان به فرمِ پیشنهاد منتقل شد؛ می‌توانید آن را دقیق‌تر کنید.";
  $("#topic-proposal-title").scrollIntoView({ behavior: "smooth", block: "center" });
}

async function submitResearchTopicProposals(event) {
  event.preventDefault();
  const form = event.currentTarget;
  const status = $("#research-topic-proposal-status");
  const topics = [...form.querySelectorAll('textarea[name="topic"]')].map((field) => field.value.trim()).filter(Boolean);
  if (topics.length < 3) {
    status.textContent = "برای ثبت، دست‌کم سه موضوع وارد کنید.";
    status.dataset.status = "rejected";
    form.querySelector('textarea[name="topic"]')?.focus();
    return;
  }
  if (topics.some((topic) => topic.length < 12 || topic.length > 500)) {
    status.textContent = "هر موضوع باید دست‌کم ۱۲ و حداکثر ۵۰۰ حرف داشته باشد.";
    status.dataset.status = "rejected";
    return;
  }
  const normalized = topics.map(normalize);
  if (new Set(normalized).size !== normalized.length) {
    status.textContent = "موضوع‌ها باید از هم متمایز باشند؛ پیشنهادهای تکراری را ویرایش کنید.";
    status.dataset.status = "rejected";
    return;
  }
  if (topics.length > 10) {
    status.textContent = "در هر نوبت حداکثر ده موضوع ثبت می‌شود.";
    status.dataset.status = "rejected";
    return;
  }
  const submission = {
    id: globalThis.crypto?.randomUUID?.() || `topic-${Date.now()}-${Math.random().toString(36).slice(2)}`,
    topics,
    retentionDays: normalizeRetentionDays(form.querySelector('[name="retentionDays"]')?.value),
    submittedAt: new Date().toISOString(),
    status: "local",
    ...(state.communityConsent ? { consentVersion: COMMUNITY_CONSENT_VERSION } : {}),
  };
  storeTopicSubmissionLocally(submission);
  form.reset();
  status.dataset.status = "accepted";
  if (!state.communityConsent) {
    status.textContent = "پیشنهاد فقط روی همین دستگاه ذخیره شد؛ برای ارسال آنلاین، رضایتِ مشارکت را در سیاست حریم خصوصی روشن کنید.";
    return;
  }
  status.textContent = "رضایت آنلاین فعال است؛ در حال فرستادن برای بازبینی…";
  try {
    const payload = await transmitTopicSubmission(submission);
    status.textContent = payload.message || "سه موضوع برای بازبینی ثبت شد.";
  } catch (error) {
    status.textContent = `${error?.message || "ارسال برای بازبینی انجام نشد."} پیشنهاد روی همین دستگاه نگه داشته شد.`;
  }
}

function resolveConcept(query) {
  const normalized = normalize(query);
  const matches = state.concepts.flatMap((concept) => (concept.aliases || []).map((alias) => ({ concept, alias: normalize(alias) })))
    .filter((item) => item.alias && normalized.includes(item.alias))
    .sort((a, b) => b.alias.length - a.alias.length);
  return matches[0]?.concept || null;
}

function findNetworkConcept(query) {
  const needle = normalize(query);
  if (!needle) return null;
  const candidates = state.concepts.map((concept, index) => {
    const title = normalize(concept.title);
    const aliases = (concept.aliases || []).map(normalize).filter(Boolean);
    const labels = [title, ...aliases].filter(Boolean);
    const matched = labels.filter((label) => needle === label || needle.includes(label));
    return {
      concept,
      index,
      exactTitle: title === needle,
      exactAlias: aliases.includes(needle),
      specificity: matched.reduce((maximum, label) => Math.max(maximum, label.length), 0),
    };
  }).filter((item) => item.specificity > 0);
  candidates.sort((a, b) => Number(b.exactTitle) - Number(a.exactTitle) || Number(b.exactAlias) - Number(a.exactAlias) || b.specificity - a.specificity || a.index - b.index);
  return candidates[0]?.concept || null;
}

function networkMetrics(records) {
  return {
    verses: records.length,
    surahs: new Set(records.map((record) => record.surah)).size,
    makki: records.filter((record) => normalize(record.revelation).includes("مکی")).length,
    madani: records.filter((record) => normalize(record.revelation).includes("مدنی")).length,
  };
}

function networkNodeId(concept) {
  return `concept:${concept.id || normalize(concept.title)}`;
}

function compileNetworkPatterns(concept) {
  const seen = new Set();
  return (concept.equivalents || []).map(([term, label]) => ({ value: normalize(term), label: String(label || term) }))
    .filter((pattern) => pattern.value.length >= 2 && !seen.has(pattern.value) && seen.add(pattern.value));
}

function findNetworkTokenPartPositions(token, part) {
  if (part.length > 2) return token.includes(part) ? [{ start: token.indexOf(part), end: token.indexOf(part) + part.length }] : [];
  const prefixes = ["ال", "و", "ف", "ب", "ك", "ل", "س"];
  const queue = [{ value: token, offset: 0 }];
  const seen = new Set();
  while (queue.length) {
    const current = queue.shift();
    const key = `${current.value}:${current.offset}`;
    if (seen.has(key)) continue;
    seen.add(key);
    if (current.value === part) return [{ start: current.offset, end: current.offset + part.length }];
    prefixes.forEach((prefix) => {
      if (!current.value.startsWith(prefix) || current.value.length - prefix.length < part.length) return;
      queue.push({ value: current.value.slice(prefix.length), offset: current.offset + prefix.length });
    });
  }
  return [];
}

function findNetworkPatternOccurrences(words, pattern) {
  const parts = pattern.value.split(" ").filter(Boolean);
  if (!parts.length || parts.length > words.length) return [];
  const occurrences = [];
  for (let start = 0; start <= words.length - parts.length; start += 1) {
    const positions = parts.map((part, offset) => findNetworkTokenPartPositions(words[start + offset], part));
    if (positions.some((matches) => !matches.length)) continue;
    occurrences.push({ start, end: start + parts.length - 1, value: pattern.value, label: pattern.label });
  }
  return occurrences;
}

function networkOccurrencesForNode(node, words) {
  const found = new Map();
  node.patterns.forEach((pattern) => findNetworkPatternOccurrences(words, pattern).forEach((occurrence) => {
    found.set(`${occurrence.start}:${occurrence.end}:${occurrence.value}`, occurrence);
  }));
  return [...found.values()];
}

function hasSeparateNetworkOccurrences(left, right) {
  return left.some((first) => right.some((second) => first.end < second.start || second.end < first.start));
}

function calculateNetworkGraphMetrics(nodes, adjacency, edges) {
  const centrality = new Map(nodes.map((node) => [node.id, 0]));
  nodes.forEach((source) => {
    const stack = [];
    const predecessors = new Map(nodes.map((node) => [node.id, []]));
    const sigma = new Map(nodes.map((node) => [node.id, 0]));
    const distance = new Map(nodes.map((node) => [node.id, -1]));
    sigma.set(source.id, 1);
    distance.set(source.id, 0);
    const queue = [source.id];
    for (let cursor = 0; cursor < queue.length; cursor += 1) {
      const current = queue[cursor];
      stack.push(current);
      (adjacency.get(current) || []).forEach((neighbor) => {
        if (distance.get(neighbor) < 0) {
          distance.set(neighbor, distance.get(current) + 1);
          queue.push(neighbor);
        }
        if (distance.get(neighbor) === distance.get(current) + 1) {
          sigma.set(neighbor, sigma.get(neighbor) + sigma.get(current));
          predecessors.get(neighbor).push(current);
        }
      });
    }
    const dependency = new Map(nodes.map((node) => [node.id, 0]));
    while (stack.length) {
      const target = stack.pop();
      predecessors.get(target).forEach((previous) => {
        const contribution = (sigma.get(previous) / sigma.get(target)) * (1 + dependency.get(target));
        dependency.set(previous, dependency.get(previous) + contribution);
      });
      if (target !== source.id) centrality.set(target, centrality.get(target) + dependency.get(target));
    }
  });

  const denominator = nodes.length > 2 ? (nodes.length - 1) * (nodes.length - 2) : 1;
  nodes.forEach((node) => {
    const neighbors = adjacency.get(node.id) || [];
    let linkedNeighborPairs = 0;
    for (let first = 0; first < neighbors.length; first += 1) {
      const linked = adjacency.get(neighbors[first]) || [];
      for (let second = first + 1; second < neighbors.length; second += 1) {
        if (linked.includes(neighbors[second])) linkedNeighborPairs += 1;
      }
    }
    node.degree = neighbors.length;
    node.localClustering = neighbors.length < 2 ? 0 : (2 * linkedNeighborPairs) / (neighbors.length * (neighbors.length - 1));
    node.betweenness = centrality.get(node.id) / denominator;
  });

  const sortedCentrality = [...nodes].sort((a, b) => b.betweenness - a.betweenness || a.title.localeCompare(b.title));
  sortedCentrality.forEach((node, index) => { node.betweennessRank = index + 1; });

  const seen = new Set();
  const components = [];
  nodes.forEach((node) => {
    if (seen.has(node.id)) return;
    const component = [];
    const queue = [node.id];
    seen.add(node.id);
    while (queue.length) {
      const current = queue.shift();
      component.push(current);
      (adjacency.get(current) || []).forEach((neighbor) => {
        if (seen.has(neighbor)) return;
        seen.add(neighbor);
        queue.push(neighbor);
      });
    }
    components.push(component);
  });
  components.sort((a, b) => b.length - a.length);
  const largest = components[0] || [];
  let distanceSum = 0;
  let reachablePairs = 0;
  largest.forEach((source) => {
    const distances = new Map([[source, 0]]);
    const queue = [source];
    for (let cursor = 0; cursor < queue.length; cursor += 1) {
      const current = queue[cursor];
      (adjacency.get(current) || []).forEach((neighbor) => {
        if (distances.has(neighbor)) return;
        distances.set(neighbor, distances.get(current) + 1);
        queue.push(neighbor);
      });
    }
    distances.forEach((distance, target) => {
      if (target === source) return;
      distanceSum += distance;
      reachablePairs += 1;
    });
  });

  return {
    nodeCount: nodes.length,
    connectedNodeCount: nodes.filter((node) => node.degree > 0).length,
    edgeCount: edges.length,
    componentCount: components.length,
    largestComponentSize: largest.length,
    averageShortestPath: reachablePairs ? distanceSum / reachablePairs : null,
    averageClustering: nodes.length ? nodes.reduce((sum, node) => sum + node.localClustering, 0) / nodes.length : 0,
  };
}

function networkRelatedHints(sourceNode, targetNode) {
  const hints = [];
  const targetPatterns = new Set(targetNode.patterns.map((pattern) => pattern.value));
  const sourcePatterns = new Set(sourceNode.patterns.map((pattern) => pattern.value));
  (sourceNode.concept.related || []).forEach(([term, label]) => {
    if (targetPatterns.has(normalize(term))) hints.push(`${sourceNode.title} ← ${label} → ${targetNode.title}`);
  });
  (targetNode.concept.related || []).forEach(([term, label]) => {
    if (sourcePatterns.has(normalize(term))) hints.push(`${targetNode.title} ← ${label} → ${sourceNode.title}`);
  });
  return [...new Set(hints)];
}

function* buildNetworkGraphSteps() {
  const nodes = state.concepts.map((concept) => ({
    id: networkNodeId(concept),
    title: concept.title,
    concept,
    patterns: compileNetworkPatterns(concept),
  }));
  const nodeById = new Map(nodes.map((node) => [node.id, node]));
  const witnessesByPair = new Map();

  for (const [recordIndex, record] of state.corpus.entries()) {
    const words = record.arabicNormalized.split(" ").filter(Boolean);
    const hits = nodes.map((node) => ({ node, occurrences: networkOccurrencesForNode(node, words) })).filter((item) => item.occurrences.length);
    for (let first = 0; first < hits.length; first += 1) {
      for (let second = first + 1; second < hits.length; second += 1) {
        const left = hits[first];
        const right = hits[second];
        const leftTerms = new Map();
        const rightTerms = new Map();
        left.occurrences.forEach((leftOccurrence) => right.occurrences.forEach((rightOccurrence) => {
          if (leftOccurrence.end < rightOccurrence.start || rightOccurrence.end < leftOccurrence.start) {
            leftTerms.set(leftOccurrence.value, leftOccurrence.label);
            rightTerms.set(rightOccurrence.value, rightOccurrence.label);
          }
        }));
        if (!leftTerms.size || !rightTerms.size) continue;
        const key = `${left.node.id}|${right.node.id}`;
        if (!witnessesByPair.has(key)) witnessesByPair.set(key, { source: left.node.id, target: right.node.id, witnesses: new Map() });
        witnessesByPair.get(key).witnesses.set(record.id, {
          leftTerms: [...leftTerms].map(([value, label]) => ({ value, label })),
          rightTerms: [...rightTerms].map(([value, label]) => ({ value, label })),
        });
      }
    }
    if ((recordIndex + 1) % 64 === 0) yield recordIndex + 1;
  }
  if (state.corpus.length % 64 !== 0) yield state.corpus.length;

  const adjacency = new Map(nodes.map((node) => [node.id, new Set()]));
  const edges = [...witnessesByPair.values()].map((edge) => {
    const sourceNode = nodeById.get(edge.source);
    const targetNode = nodeById.get(edge.target);
    edge.id = `edge:${edge.source}|${edge.target}`;
    edge.weight = edge.witnesses.size;
    edge.records = [...edge.witnesses.keys()].map((id) => state.recordById.get(id)).filter(Boolean);
    edge.metrics = networkMetrics(edge.records);
    edge.dictionaryHints = networkRelatedHints(sourceNode, targetNode);
    adjacency.get(edge.source).add(edge.target);
    adjacency.get(edge.target).add(edge.source);
    return edge;
  });
  const adjacencyLists = new Map([...adjacency].map(([id, neighbors]) => [id, [...neighbors]]));
  const metrics = calculateNetworkGraphMetrics(nodes, adjacencyLists, edges);
  const edgesByNode = new Map(nodes.map((node) => [node.id, []]));
  edges.forEach((edge) => {
    edgesByNode.get(edge.source).push(edge);
    edgesByNode.get(edge.target).push(edge);
  });
  edgesByNode.forEach((items) => items.sort((a, b) => b.weight - a.weight || a.id.localeCompare(b.id)));
  return { nodes, nodeById, edges, edgesByNode, adjacency: adjacencyLists, metrics };
}

function buildNetworkGraph() {
  const steps = buildNetworkGraphSteps();
  let step = steps.next();
  while (!step.done) step = steps.next();
  return step.value;
}

async function buildNetworkGraphProgressively() {
  const steps = buildNetworkGraphSteps();
  const total = state.corpus.length;
  let reported = 0;
  let step = steps.next();
  while (!step.done) {
    const progress = step.value;
    if (progress === total || progress - reported >= 384) {
      const status = $("#network-status");
      if (status && state.screen === "network") {
        status.textContent = "در حال بررسی آیه‌ها برای یافتن واژه‌های هم‌نشین…";
      }
      reported = progress;
    }
    await new Promise((resolve) => window.setTimeout(resolve, 0));
    step = steps.next();
  }
  return step.value;
}

function networkBranchFromEdge(edge, rootNode, graph, customRoot = null) {
  const neighborId = edge.source === rootNode.id ? edge.target : edge.source;
  const neighbor = graph.nodeById.get(neighborId);
  const rootIsSource = edge.source === rootNode.id;
  const hints = edge.dictionaryHints || [];
  const matches = [...edge.witnesses].map(([verseId, evidence]) => {
    const record = state.recordById.get(verseId);
    if (!record) return null;
    const rootTerms = rootIsSource ? evidence.leftTerms : evidence.rightTerms;
    const neighborTerms = rootIsSource ? evidence.rightTerms : evidence.leftTerms;
    return {
      ...record,
      evidence: [{
        type: hints.length ? "suggested" : "collocation",
        label: `${rootNode.title} [${rootTerms.map((term) => term.label).join("، ")}] ↔ ${neighbor.title} [${neighborTerms.map((term) => term.label).join("، ")}]`,
        source: customRoot ? `${evidence.source || "متن عربی"} · هم‌نشینی در یک آیه` : "متن عربی · هم‌نشینی در یک آیه",
        origin: hints.length ? `هم‌نشینیِ مشاهده‌شده؛ سرنخ واژه‌نامه: ${hints.join("؛ ")}` : "هم‌نشینیِ مشاهده‌شده در یک آیه",
      }],
      type: hints.length ? "suggested" : "collocation",
      score: edge.weight,
    };
  }).filter(Boolean).sort((a, b) => a.surah - b.surah || a.ayah - b.ayah);
  return {
    id: neighborId,
    neighbor,
    label: neighbor.title,
    rawTerm: neighbor.title,
    kind: hints.length ? "suggested" : "collocation",
    type: hints.length ? "suggested" : "collocation",
    origin: hints.length ? `هم‌نشینی در یک آیه؛ سرنخ واژه‌نامه: ${hints.join("؛ ")}` : "هم‌نشینی واژگانی در یک آیه",
    dictionaryHints: hints,
    edge,
    metrics: edge.metrics,
    matches,
    customRoot: Boolean(customRoot),
  };
}

function buildCustomNetworkModel(query, graph) {
  const value = normalize(query);
  const fromTranslation = /[پچژگۀ\u06a9\u06cc]/.test(query);
  const field = fromTranslation ? "persianNormalized" : "arabicNormalized";
  const customRoot = { id: `custom:${value}`, title: String(query).trim(), concept: null };
  const branchesByNode = new Map();
  graph.nodes.forEach((node) => branchesByNode.set(node.id, { node, witnesses: new Map() }));

  state.corpus.forEach((record) => {
    const queryWords = record[field].split(" ").filter(Boolean);
    const queryOccurrences = findNetworkPatternOccurrences(queryWords, { value, label: query });
    if (!queryOccurrences.length) return;
    const arabicWords = record.arabicNormalized.split(" ").filter(Boolean);
    graph.nodes.forEach((node) => {
      const conceptOccurrences = networkOccurrencesForNode(node, arabicWords);
      if (!conceptOccurrences.length) return;
      if (!fromTranslation && !hasSeparateNetworkOccurrences(queryOccurrences, conceptOccurrences)) return;
      const terms = new Map();
      conceptOccurrences.forEach((occurrence) => terms.set(occurrence.value, occurrence.label));
      branchesByNode.get(node.id).witnesses.set(record.id, {
        leftTerms: [{ value, label: String(query).trim() }],
        rightTerms: [...terms].map(([termValue, label]) => ({ value: termValue, label })),
        source: fromTranslation ? "ترجمهٔ فارسی + متن عربی" : "متن عربی",
      });
    });
  });

  const branches = [...branchesByNode.values()].filter((item) => item.witnesses.size).map((item) => {
    const witnesses = new Map([...item.witnesses].map(([verseId, evidence]) => [verseId, { leftTerms: evidence.leftTerms, rightTerms: evidence.rightTerms, source: evidence.source }]));
    const records = [...witnesses.keys()].map((id) => state.recordById.get(id)).filter(Boolean);
    const edge = {
      source: customRoot.id,
      target: item.node.id,
      weight: witnesses.size,
      witnesses,
      records,
      metrics: networkMetrics(records),
      dictionaryHints: [],
    };
    return networkBranchFromEdge(edge, customRoot, graph, customRoot);
  }).sort((a, b) => b.metrics.verses - a.metrics.verses || a.label.localeCompare(b.label));
  return { branches, rootNode: customRoot };
}

function buildNetworkModel(query) {
  const graph = state.networkGraph || buildNetworkGraph();
  const concept = findNetworkConcept(query);
  const conceptNode = concept ? graph.nodeById.get(networkNodeId(concept)) : null;
  const rootNode = conceptNode || { id: `custom:${normalize(query)}`, title: String(query).trim(), concept: null };
  const custom = conceptNode ? null : buildCustomNetworkModel(query, graph);
  const branches = conceptNode
    ? (graph.edgesByNode.get(conceptNode.id) || []).map((edge) => networkBranchFromEdge(edge, conceptNode, graph))
    : custom.branches;
  const combined = new Map();
  branches.forEach((branch) => branch.matches.forEach((match) => {
    const existing = combined.get(match.id);
    if (!existing) {
      combined.set(match.id, { ...match, evidence: [...match.evidence] });
      return;
    }
    existing.evidence.push(...match.evidence);
    existing.score += match.score;
  }));
  const matches = [...combined.values()].sort((a, b) => b.score - a.score || a.surah - b.surah || a.ayah - b.ayah);
  const neighborIds = new Set(branches.map((branch) => branch.id));
  const crossLinks = conceptNode ? graph.edges.filter((edge) => neighborIds.has(edge.source) && neighborIds.has(edge.target)) : [];
  return {
    query: String(query).trim(),
    title: concept?.title || String(query).trim(),
    concept,
    rootNode,
    branches,
    matches,
    selectedBranch: "all",
    visibleGroups: [],
    graphMetrics: graph.metrics,
    crossLinks: crossLinks.sort((a, b) => b.weight - a.weight).slice(0, 20),
    crossLinkCount: crossLinks.length,
    graph,
  };
}

function renderNetworkSuggestions() {
  const container = $("#network-suggestions");
  if (!container) return;
  const suggestions = ["صبر", "آزمون و صبر", "رحمت", "عدالت", "توبه", "هدایت", "تقوا", "توحید"];
  container.innerHTML = suggestions.map((topic) => `<button type="button" data-network-topic="${escapeHTML(topic)}">${escapeHTML(topic)}</button>`).join("");
}

function openNetwork(query = "صبر", shouldNavigate = true) {
  const cleaned = String(query || "").trim();
  const status = $("#network-status");
  if (!cleaned) {
    if (status) status.textContent = "یک واژه یا مفهوم برای بررسی وارد کنید.";
    return;
  }
  if (!state.corpus.length) {
    state.network = { query: cleaned };
    if (status) status.textContent = "متن قرآن در حال آماده‌شدن است؛ کمی بعد دوباره تلاش کنید.";
    if (shouldNavigate) navigate("network");
    else showScreen("network");
    return;
  }
  if (!state.networkGraph) {
    state.network = { query: cleaned };
    if (status) status.textContent = "در حال آماده‌کردنِ پیوندهای واژگانی…";
    if (shouldNavigate) navigate("network");
    else showScreen("network");
    if (!state.networkGraphLoading) {
      state.networkGraphLoading = true;
      window.setTimeout(async () => {
        try {
          state.networkGraph = await buildNetworkGraphProgressively();
          state.networkGraphLoading = false;
          if (state.screen === "network" && state.network?.query) openNetwork(state.network.query, false);
        } catch (error) {
          state.networkGraphLoading = false;
          const networkStatus = $("#network-status");
          if (networkStatus) networkStatus.textContent = "نمایشِ هم‌نشینی‌های واژگانی آماده نشد. دوباره تلاش کنید.";
        }
      }, 25);
    }
    return;
  }
  state.network = buildNetworkModel(cleaned);
  $("#network-query").value = cleaned;
  if (status) status.textContent = "";
  renderNetwork();
  if (shouldNavigate) navigate("network");
  else showScreen("network");
}

function currentNetworkMatches() {
  if (!state.network || state.network.selectedBranch === "all") return state.network?.matches || [];
  return state.network.branches.find((branch) => branch.id === state.network.selectedBranch)?.matches || [];
}

function networkVerseCard(match) {
  const evidence = match.evidence || [];
  const chips = evidence.slice(0, 4).map((item) => {
    const relation = item.type === "suggested" ? "هم‌نشینی و پیوندِ واژگانی" : "هم‌نشینی در یک آیه";
    return `<span class="network-evidence-chip ${item.type === "suggested" ? "strategic" : "direct"}">${relation}: ${escapeHTML(item.label)} · ${escapeHTML(item.source)}</span>`;
  }).join("");
  const extra = evidence.length > 4 ? `<span class="network-evidence-chip">+${faNumber(evidence.length - 4)} پیوند دیگر</span>` : "";
  return `<button class="network-verse-node" type="button" data-network-verse="${escapeHTML(match.id)}">
    <span class="network-verse-node-head"><bdi dir="ltr">${escapeHTML(faNumber(match.surah))}:${escapeHTML(faNumber(match.ayah))}</bdi><i>${escapeHTML(match.revelation)}</i></span>
    <span class="network-verse-arabic" lang="ar" dir="rtl">${escapeHTML(compactSourceText(match.arabic, 175))}</span>
    <span class="network-verse-persian">${escapeHTML(compactSourceText(match.persian, 190))}</span>
    <span class="network-evidence-chips">${chips}${extra}</span>
  </button>`;
}

function populateNetworkBranchVerses(details) {
  if (!state.network || !details) return;
  const container = details.querySelector(".network-branch-verse-nodes");
  if (!container || container.dataset.rendered === "true") return;
  const branch = state.network.branches.find((item) => item.id === details.dataset.networkBranchVerses);
  container.innerHTML = branch ? branch.matches.map((match) => `<button class="network-map-verse-node" type="button" data-network-map-verse="${escapeHTML(match.id)}">
    <bdi dir="ltr">${escapeHTML(faNumber(match.surah))}:${escapeHTML(faNumber(match.ayah))}</bdi>
    <span>${escapeHTML(match.revelation)} · ${escapeHTML(match.evidence[0]?.label || branch.label)}</span>
  </button>`).join("") : "";
  container.dataset.rendered = "true";
}

function populateNetworkSurahGroup(details) {
  if (!state.network || !details) return;
  const container = details.querySelector(".network-surah-verse-list");
  if (!container || container.dataset.rendered === "true") return;
  const surah = Number(details.dataset.networkSurah);
  const group = state.network.visibleGroups.find((item) => item.surah === surah);
  container.innerHTML = group ? group.matches.map(networkVerseCard).join("") : "";
  container.dataset.rendered = "true";
}

function openNetworkVerse(verseId) {
  if (!state.network) return;
  state.matches = state.network.matches;
  state.query = state.network.query;
  state.concept = state.network.concept;
  state.terms = state.network.branches.map((branch) => ({ value: branch.neighbor?.patterns?.map((pattern) => pattern.value).join(" / ") || "", label: branch.label, type: "related", scope: "arabic", origin: branch.origin }));
  state.shown = PAGE_SIZE;
  state.filter = "all";
  state.contextVerseId = verseId;
  openVerse(verseId);
}

function renderNetworkResults() {
  if (!state.network) return;
  const matches = currentNetworkMatches();
  const groups = new Map();
  matches.forEach((match) => {
    if (!groups.has(match.surah)) groups.set(match.surah, { surah: match.surah, name: match.surahName, revelation: match.revelation, matches: [] });
    groups.get(match.surah).matches.push(match);
  });
  state.network.visibleGroups = [...groups.values()].sort((a, b) => a.surah - b.surah);
  const metrics = networkMetrics(matches);
  const branch = state.network.branches.find((item) => item.id === state.network.selectedBranch);
  const selectedLabel = branch ? `هم‌نشینی با «${branch.label}»` : `هم‌نشینی‌های «${state.network.title}»`;
  $("#network-results-description").textContent = matches.length
    ? `${faNumber(metrics.verses)} آیهٔ هم‌شاهد در ${faNumber(metrics.surahs)} سوره · ${selectedLabel}.`
    : `برای ${selectedLabel} آیهٔ هم‌شاهدی پیدا نشد؛ مفهومِ دیگری را هم امتحان کنید.`;
  const container = $("#network-results");
  if (!state.network.visibleGroups.length) {
    container.innerHTML = `<div class="network-empty"><b>آیهٔ هم‌نشینی پیدا نشد.</b><span>واژهٔ دیگری را امتحان کنید؛ نبودِ شاهد در این مسیر، نبودِ پیوندِ معنایی را ثابت نمی‌کند.</span></div>`;
    return;
  }
  container.innerHTML = state.network.visibleGroups.map((group, index) => `<details class="network-surah-cluster" data-network-surah="${group.surah}" ${index === 0 ? "open" : ""}>
    <summary><b>${escapeHTML(group.name)} · ${faNumber(group.surah)}</b><span>${escapeHTML(group.revelation)} · ${faNumber(group.matches.length)} آیه</span></summary>
    <div class="network-surah-verse-list" data-rendered="false"></div>
  </details>`).join("");
  const firstOpen = container.querySelector(".network-surah-cluster[open]");
  if (firstOpen) populateNetworkSurahGroup(firstOpen);
}

function networkSvgMap(network) {
  const visibleBranches = network.branches.slice(0, 36);
  const centerX = 500;
  const centerY = 350;
  const radius = visibleBranches.length > 24 ? 265 : visibleBranches.length > 12 ? 235 : 175;
  const positions = new Map();
  visibleBranches.forEach((branch, index) => {
    const angle = (-Math.PI / 2) + (2 * Math.PI * index) / Math.max(visibleBranches.length, 1);
    positions.set(branch.id, { x: centerX + radius * Math.cos(angle), y: centerY + radius * Math.sin(angle), branch });
  });
  const crossEdges = network.crossLinks.map((edge) => {
    const source = positions.get(edge.source);
    const target = positions.get(edge.target);
    if (!source || !target) return "";
    return `<line class="network-svg-cross-edge" x1="${source.x.toFixed(1)}" y1="${source.y.toFixed(1)}" x2="${target.x.toFixed(1)}" y2="${target.y.toFixed(1)}" stroke-width="${Math.min(3.5, 1 + Math.log2(edge.weight + 1) * 0.45).toFixed(1)}"><title>${escapeHTML(source.branch.label)} ↔ ${escapeHTML(target.branch.label)} · ${faNumber(edge.weight)} آیه</title></line>`;
  }).join("");
  const rootEdges = visibleBranches.map((branch) => {
    const point = positions.get(branch.id);
    return `<line class="network-svg-root-edge ${branch.kind === "suggested" ? "suggested" : ""}" x1="${centerX}" y1="${centerY}" x2="${point.x.toFixed(1)}" y2="${point.y.toFixed(1)}" stroke-width="${Math.min(5, 1 + Math.log2(branch.metrics.verses + 1) * 0.5).toFixed(1)}"><title>${escapeHTML(network.title)} ↔ ${escapeHTML(branch.label)} · ${faNumber(branch.metrics.verses)} آیه</title></line>`;
  }).join("");
  const nodes = visibleBranches.map((branch) => {
    const point = positions.get(branch.id);
    const shortLabel = [...branch.label].length > 8 ? `${[...branch.label].slice(0, 8).join("")}…` : branch.label;
    const selected = network.selectedBranch === branch.id;
    return `<g class="network-svg-node ${branch.kind === "suggested" ? "suggested" : ""} ${selected ? "selected" : ""}" data-network-branch="${escapeHTML(branch.id)}" role="button" tabindex="0" aria-label="${escapeHTML(branch.label)}، ${faNumber(branch.metrics.verses)} آیهٔ هم‌نشینی" aria-pressed="${selected}">
      <title>${escapeHTML(branch.label)} · ${faNumber(branch.metrics.verses)} آیهٔ شاهد</title>
      <circle cx="${point.x.toFixed(1)}" cy="${point.y.toFixed(1)}" r="21"></circle>
      <text class="network-svg-label" x="${point.x.toFixed(1)}" y="${(point.y + 3).toFixed(1)}" text-anchor="middle" direction="rtl">${escapeHTML(shortLabel)}</text>
    </g>`;
  }).join("");
  const rootPressed = network.selectedBranch === "all";
  return `<div class="network-radial-scroll"><svg class="network-radial-svg" viewBox="0 0 1000 700" role="group" aria-label="هم‌نشینی واژه‌ها در آیات">
    <g aria-hidden="true">${crossEdges}${rootEdges}</g>
    <g class="network-svg-root ${rootPressed ? "selected" : ""}" data-network-branch="all" role="button" tabindex="0" aria-label="${escapeHTML(network.title)}، نمایش همهٔ هم‌نشینی‌ها" aria-pressed="${rootPressed}">
      <title>مفهومِ کانونی: ${escapeHTML(network.title)}</title><circle cx="${centerX}" cy="${centerY}" r="42"></circle>
      <text class="network-svg-root-label" x="${centerX}" y="${centerY + 4}" text-anchor="middle" direction="rtl">${escapeHTML([...network.title].slice(0, 12).join("") + ([...network.title].length > 12 ? "…" : ""))}</text>
    </g>
    <g>${nodes}</g>
  </svg></div><p class="network-svg-caption">هم‌نشینی‌های هر واژه را در آیه‌های شاهد و فهرستِ پایین‌تر بررسی کنید.</p>`;
}

function renderNetwork() {
  if (!state.network) return;
  const network = state.network;
  const evidenceMetrics = networkMetrics(network.matches);
  const rootProfile = network.concept
    ? `«${escapeHTML(network.title)}» با ${faNumber(network.branches.length)} واژهٔ هم‌نشین پیوند دارد. هر واژه را باز کنید تا آیه‌های شاهد را ببینید.`
    : `برای این عبارت، واژه‌های هم‌نشین در آیاتِ شاهد نمایش داده می‌شوند. برای بررسیِ دقیق‌تر، متن و سیاقِ هر آیه را بخوانید.`;
  $("#network-query").value = network.query;
  $("#network-overview").innerHTML = `<div class="network-stat-grid">
    <article><b>${faNumber(evidenceMetrics.verses)}</b><span>آیهٔ هم‌شاهد</span></article>
    <article><b>${faNumber(evidenceMetrics.surahs)}</b><span>سورهٔ مرتبط</span></article>
    <article><b>${faNumber(network.branches.length)}</b><span>واژهٔ هم‌نشین</span></article>
  </div><p class="network-node-profile">${rootProfile}</p>`;

  const branches = network.branches.map((branch) => {
    const selected = network.selectedBranch === branch.id;
    const edgeLabel = branch.kind === "suggested" ? "هم‌نشینی و پیوندِ واژگانی" : "هم‌نشینی در یک آیه";
    return `<article class="network-branch-card ${branch.kind === "suggested" ? "strategic" : "direct"}">
      <button class="network-branch-node ${selected ? "active" : ""}" type="button" data-network-branch="${escapeHTML(branch.id)}" aria-pressed="${selected}">
        <span class="network-edge-type">${escapeHTML(edgeLabel)}</span><b>${escapeHTML(branch.label)}</b>
        <small>${faNumber(branch.metrics.verses)} آیهٔ مشترک · ${faNumber(branch.metrics.surahs)} سوره</small>
        <span class="network-period-counts"><i>مکی ${faNumber(branch.metrics.makki)}</i><i>مدنی ${faNumber(branch.metrics.madani)}</i></span>
      </button>
      <p class="network-branch-source">${escapeHTML(branch.origin)}</p>
      <details class="network-branch-verses" data-network-branch-verses="${escapeHTML(branch.id)}">
        <summary><span>آیه‌های هم‌نشینی</span><bdi>${faNumber(branch.metrics.verses)} آیه</bdi></summary>
        <div class="network-branch-verse-nodes" data-rendered="false"></div>
      </details>
      <button class="network-focus-button" type="button" data-network-focus="${escapeHTML(branch.rawTerm)}">آیه‌های این مفهوم را ببین ←</button>
    </article>`;
  }).join("");
  const crossLinks = network.crossLinks.map((edge) => {
    const left = network.graph.nodeById.get(edge.source);
    const right = network.graph.nodeById.get(edge.target);
    if (!left || !right) return "";
    return `<button class="network-cross-link" type="button" data-network-focus="${escapeHTML(left.title)}"><b>${escapeHTML(left.title)} ↔ ${escapeHTML(right.title)}</b><span>${faNumber(edge.weight)} آیهٔ شاهد · ${faNumber(edge.metrics.surahs)} سوره</span></button>`;
  }).join("");
  const crossLinkPanel = network.crossLinkCount ? `<details class="network-cross-links">
    <summary><b>پیوندهای دیگر میان واژه‌های هم‌نشین</b><span>${faNumber(network.crossLinkCount)} پیوند</span></summary>
    <div class="network-cross-link-list">${crossLinks}</div>
    <p>هر واژه را انتخاب کنید تا آیه‌های هم‌نشینِ آن را جداگانه ببینید.</p>
  </details>` : "";
  $("#network-map").innerHTML = `<div class="network-map-canvas">
    <p class="network-map-caption">واژه‌ای را برگزینید تا آیه‌های هم‌نشین و پیوندهای معناییِ آن را ببینید.</p>
    ${networkSvgMap(network)}
    <div class="network-branch-grid">${branches || `<p class="network-empty">برای این واژه، آیهٔ هم‌نشینی پیدا نشد؛ این نبودِ نتیجه به‌تنهایی نبودِ پیوندِ معنایی را ثابت نمی‌کند.</p>`}</div>
    ${crossLinkPanel}
    <p class="network-map-limit">این هم‌نشینی‌ها سرنخی برای پژوهش‌اند، نه داوریِ نهایی دربارهٔ معنا؛ متن، سیاق و دیدگاه‌های تفسیری را هم بسنجید.</p>
  </div>`;
  renderNetworkResults();
}

function probablyArabic(value) {
  const raw = String(value || "");
  return /[يكىةىأإؤء]/.test(raw) || normalize(raw).split(" ").join("").length <= 4;
}

function uniqueTerms(terms) {
  const seen = new Set();
  return terms.filter((term) => {
    const key = `${term.scope}:${term.value}:${term.matchMode || "exact"}`;
    if (!term.value || seen.has(key)) return false;
    seen.add(key);
    return true;
  });
}

function buildTerms(query, concept, includeTranslation, manualArabic = "") {
  const normalizedQuery = normalize(query);
  const terms = manualArabic.split(/[،,]/).map((value) => value.trim()).filter(Boolean).map((value) => ({
    value: normalize(value), label: `واژهٔ عربیِ شما: ${value}`, type: "exact", scope: "arabic", origin: "کلیدواژهٔ عربیِ کاربر",
  }));
  if (concept) {
    (concept.equivalents || []).forEach(([term, label]) => terms.push({
      value: normalize(term), label, type: "equivalent", scope: "arabic", origin: "معادل قرآنیِ واژه‌نامه",
    }));
    (concept.related || []).forEach(([term, label]) => terms.push({
      value: normalize(term), label, type: "related", scope: "arabic", origin: "پیوند مرتبطِ واژه‌نامه",
    }));
  }
  const isKnownEquivalent = (concept?.equivalents || []).some(([term]) => normalize(term) === normalizedQuery);
  if (probablyArabic(query) && (!concept || isKnownEquivalent)) {
    terms.unshift({
      value: normalizedQuery, label: "عبارت عربیِ کاربر", type: "exact", scope: "arabic", origin: "عبارتِ کاربر",
    });
  }
  if (includeTranslation) {
    terms.unshift({
      value: normalizedQuery, label: "عبارت فارسیِ کاربر", type: "exact", scope: "persian", origin: "جست‌وجوی دقیق در ترجمه",
    });
  }
  return uniqueTerms(terms);
}

function typeLabel(type) {
  return { equivalent: "معادل", related: "موضوع/هم‌معنا", exact: "کلیدواژه یا هم‌ریشه" }[type] || "شاهد";
}

function searchTermMatchesRecord(record, term) {
  if (term.scope === "persian") {
    return { matched: window.QuranRootSearch.containsExactPhrase(record.persianNormalized, term.value), rootMatches: [] };
  }
  if (term.matchMode === "root") {
    const rootMatches = window.QuranRootSearch.matchesRoot(record, term.value, state.rootIndex, normalize);
    if (rootMatches.length) return { matched: true, rootMatches };
    // If the typed form is not represented in the morphology file, still allow
    // its exact Quranic surface form; never fall back to substring matching.
    return { matched: window.QuranRootSearch.containsExactPhrase(record.arabicNormalized, term.value), rootMatches: [] };
  }
  return { matched: window.QuranRootSearch.containsExactPhrase(record.arabicNormalized, term.value), rootMatches: [] };
}

function evaluateRecord(record, terms) {
  const evidence = [];
  terms.forEach((term) => {
    const match = searchTermMatchesRecord(record, term);
    if (!match.matched) return;
    const inArabic = term.scope !== "persian";
    evidence.push({
      ...term,
      source: inArabic ? (term.matchMode === "root" ? "متن عربی · نمایهٔ صرفی" : "متن عربی") : "ترجمهٔ فارسی",
      ...(match.rootMatches.length ? { matchedRoots: match.rootMatches } : {}),
    });
  });
  if (!evidence.length) return null;
  const rank = { exact: 30, equivalent: 12, related: 3 };
  const type = evidence.some((item) => item.type === "exact") ? "exact"
    : evidence.some((item) => item.type === "equivalent") ? "equivalent" : "related";
  return { ...record, evidence, type, score: evidence.reduce((sum, item) => sum + rank[item.type], 0) };
}

function searchResearchFields() {
  const values = {
    keyword: $("#keyword-query").value.trim(),
    concept: $("#concept-query").value.trim(),
    quranicEquivalent: $("#quranic-equivalent-query").value.trim(),
    translationEquivalent: $("#translation-equivalent-query").value.trim(),
    semantic: $("#semantic-query").value.trim(),
    root: $("#root-query").value.trim(),
  };
  const status = $("#search-status");
  const primary = values.keyword || values.concept || values.quranicEquivalent || values.translationEquivalent || values.semantic || values.root;
  if (!primary) {
    status.textContent = "دست‌کم یکی از مسیرهای جست‌وجو را وارد کنید.";
    $("#keyword-query").focus();
    return;
  }

  const conceptMatch = resolveConcept(values.concept);
  const semanticMatch = resolveConcept(values.semantic);
  const activeConcept = conceptMatch || semanticMatch || resolveConcept(primary);
  const terms = [];
  const splitTerms = (value, label, type, origin, scope = "arabic", compact = false, matchMode = "") => value.split(/[،,]/).map((item) => item.trim()).filter(Boolean).forEach((item) => {
    const itemScope = scope === "auto" ? (probablyArabic(item) ? "arabic" : "persian") : scope;
    terms.push({
      value: compact ? normalize(item).replaceAll(" ", "") : normalize(item),
      label: `${label}: ${item}`,
      type,
      scope: itemScope,
      origin,
      ...(matchMode ? { matchMode } : {}),
    });
  });
  const addConcept = (concept, origin, modes = ["equivalents", "related"]) => {
    if (!concept) return;
    if (modes.includes("equivalents")) (concept.equivalents || []).forEach(([term, label]) => terms.push({
      value: normalize(term), label, type: "equivalent", scope: "arabic", origin,
    }));
    if (modes.includes("related")) (concept.related || []).forEach(([term, label]) => terms.push({
      value: normalize(term), label, type: "related", scope: "arabic", origin,
    }));
  };

  splitTerms(values.keyword, "کلیدواژه", "exact", "کلیدواژهٔ واردشده", "auto");
  splitTerms(values.root, "هم‌ریشه / صورت", "exact", "ریشه یا صورتِ عربیِ واردشده", "arabic", true, "root");
  splitTerms(values.quranicEquivalent, "معادل قرآنی", "equivalent", "معادل قرآنیِ واردشده", "arabic");
  splitTerms(values.translationEquivalent, "معادل ترجمه", "equivalent", "معادلِ واردشده در ترجمهٔ فارسی", "persian");
  addConcept(conceptMatch, "موضوع/مفهومِ واژه‌نامه");
  addConcept(semanticMatch, "هم‌معنا/مترادفِ واژه‌نامه", ["equivalents", "related"]);
  if (values.semantic && !semanticMatch) splitTerms(values.semantic, "هم‌معنا یا مترادفِ واردشده", "related", "واژهٔ نزدیک بدون نگاشت واژه‌نامه", "auto");
  if (values.concept && !conceptMatch) splitTerms(values.concept, "موضوع یا مفهومِ واردشده", "related", "موضوعِ بدون نگاشتِ واژه‌نامه", "auto");

  state.terms = uniqueTerms(terms);
  if (!state.terms.length) {
    status.textContent = "برای این ورودی هنوز مسیر قابل جست‌وجویی ساخته نشد؛ یک کلیدواژه، معادل یا صورت عربی وارد کنید.";
    return;
  }
  state.query = primary;
  state.concept = activeConcept;
  state.matches = state.corpus.map((record) => evaluateRecord(record, state.terms)).filter(Boolean)
    .sort((a, b) => b.score - a.score || a.surah - b.surah || a.ayah - b.ayah);
  state.shown = PAGE_SIZE;
  state.filter = "all";
  state.contextVerseId = state.matches[0]?.id || null;
  state.inlineStudy = { verseId: null, tab: "notes" };
  state.selected = null;
  status.textContent = "";
  renderResults();
  navigate("results");
}

function runStarter(query) {
  $("#concept-query").value = query;
  ["#keyword-query", "#quranic-equivalent-query", "#translation-equivalent-query", "#semantic-query", "#root-query"].forEach((selector) => { $(selector).value = ""; });
  searchResearchFields();
}

function renderTermGroups() {
  const byType = ["equivalent", "related", "exact"].map((type) => ({ type, terms: state.terms.filter((term) => term.type === type) })).filter((group) => group.terms.length);
  $("#active-terms").innerHTML = byType.map((group) => `<span class="term-group ${group.type === "related" ? "related" : ""}"><b>${typeLabel(group.type)}:</b> ${group.terms.map((term) => escapeHTML(term.label)).join("، ")}</span>`).join("");
}

function resultsByFilter() {
  // «فهم آیه در سیاق» یک نمای تحلیلی است، نه یک لایهٔ حذف‌کنندهٔ نتایج.
  return state.filter === "all" || state.filter === "context" ? state.matches : state.matches.filter((item) => item.type === state.filter);
}

function recordsForEvidence(evidence) {
  if (!evidence?.value) return [];
  const field = evidence.scope === "persian" ? "persianNormalized" : "arabicNormalized";
  return state.corpus.filter((record) => record[field].includes(evidence.value));
}

function evidenceDistribution(verse) {
  return verse.evidence.map((evidence) => {
    const records = recordsForEvidence(evidence);
    return {
      ...evidence,
      count: records.length,
      surahs: new Set(records.map((record) => record.surah)).size,
      references: records.slice(0, 6).map((record) => record.reference),
    };
  });
}

function closeReadingPrompts(verse) {
  const label = verse.evidence[0]?.label || state.query;
  const occurrence = evidenceDistribution(verse).find((item) => item.count)?.count;
  return [
    `«${label}» در جملهٔ این آیه چه چیزی را توصیف می‌کند و چه نشانه‌ای در خودِ عبارت برای آن دارید؟`,
    "رابطهٔ آیه با جمله یا آیهٔ پیش و پس چیست: توضیح، تقابل، نتیجه، نمونه یا موضوعی تازه؟",
    occurrence ? `این صورتِ واژه در ${faNumber(occurrence)} موضع دیده می‌شود؛ پیش از هر تعمیم، کاربرد و سیاقِ مواضع را مقایسه کنید.` : "برای سنجشِ معنا، کاربردهای دیگرِ واژه و سیاقِ هر موضع را نیز مقایسه کنید.",
  ];
}

function renderContextStudy() {
  const container = $("#context-study");
  if (state.filter !== "context") {
    container.hidden = true;
    container.innerHTML = "";
    return;
  }
  const verse = state.matches.find((item) => item.id === state.contextVerseId) || state.matches[0];
  if (!verse) {
    container.hidden = true;
    return;
  }
  state.contextVerseId = verse.id;
  const localContext = getContext(verse);
  const distributions = evidenceDistribution(verse);
  const chooser = state.matches.slice(0, Math.max(state.shown, PAGE_SIZE));
  container.hidden = false;
  container.innerHTML = `<section class="context-workspace" aria-labelledby="context-reading-title">
    <div class="context-workspace-head"><div><p class="eyebrow">فهم آیه در سیاق</p><h3 id="context-reading-title">خوانشِ متن‌محورِ ${escapeHTML(verse.reference)}</h3></div><span>${faNumber(verse.surah)}:${faNumber(verse.ayah)} · ${escapeHTML(verse.revelation)}</span></div>
    <p class="reading-notice">این مطالعه جای تفسیرِ نهایی را نمی‌گیرد؛ آیه، آیاتِ پیش و پس و چند پرسشِ راهنما را کنار هم می‌آورد تا معنای متن سنجیده شود.</p>
    ${chooser.length > 1 ? `<div class="context-selector" role="list" aria-label="انتخاب آیه برای خوانش سیاق">${chooser.map((item) => `<button type="button" data-context-study-id="${escapeHTML(item.id)}" class="${item.id === verse.id ? "active" : ""}" role="listitem">${escapeHTML(item.reference)}</button>`).join("")}</div>` : ""}
    <div class="context-window">${localContext.map((item) => `<article class="context-window-verse ${item.id === verse.id ? "current" : ""}"><b>${escapeHTML(item.reference)}${item.id === verse.id ? " · آیهٔ پژوهش" : ""}</b><p lang="ar" dir="rtl">${escapeHTML(item.arabic)}</p><small>${escapeHTML(item.persian)}</small></article>`).join("")}</div>
    <div class="semantic-reading-grid">
      <section><h4>شاهدِ بازیابی</h4><ul>${distributions.map((item) => `<li><b>${escapeHTML(item.label)}</b><span>${escapeHTML(item.source || "متن")}</span></li>`).join("")}</ul></section>
      <section><h4>گسترهٔ کاربردِ واژه</h4><ul>${distributions.map((item) => item.count ? `<li><b>${faNumber(item.count)} آیه در ${faNumber(item.surahs)} سوره</b><span>${escapeHTML(item.references.join("، "))}${item.count > item.references.length ? " …" : ""}</span></li>` : `<li><b>${escapeHTML(item.label)}</b><span>این آیه از مسیرِ موضوعی برگزیده شده است؛ پیوندِ آن را در متن و تفسیر بررسی کنید.</span></li>`).join("")}</ul></section>
      <section class="reading-questions"><h4>پرسش‌های ظرفیت معنایی</h4><ol>${closeReadingPrompts(verse).map((prompt) => `<li>${escapeHTML(prompt)}</li>`).join("")}</ol></section>
    </div>
  </section>`;
}

function renderResults() {
  const allSurahs = new Set(state.matches.map((item) => item.surah)).size;
  const equivalentCount = state.matches.filter((item) => item.type === "equivalent" || item.type === "exact").length;
  const relatedCount = state.matches.filter((item) => item.type === "related").length;
  const title = state.concept?.title || state.query;
  $("#result-topic").textContent = title;
  $("#result-summary").textContent = !state.terms.length
    ? `این فهرست از مسیر پژوهشیِ «${state.query}» آمده است. برای تفسیر یا پیامِ داستان، آیه‌ها را در پروندهٔ مستقل و منابعِ ارجاع‌دار بررسی کنید.`
    : state.concept
      ? `برای «${title}»، ${faNumber(equivalentCount)} شاهدِ واژگانیِ عربی و ${faNumber(relatedCount)} پیوندِ مرتبط پیدا شد. هر پیوند مرتبط از معادل قرآنی جدا نگه داشته شده است.`
      : `آیه‌های زیر برای عبارتِ «${state.query}» یافته شده‌اند؛ متن و سیاقِ هر آیه را برای بررسیِ دقیق‌تر بخوانید.`;
  renderTermGroups();
  renderVerseList();
}

const STUDY_COMMANDS = new Set([
  "اعبدوا", "اتقوا", "انفقوا", "اقيموا", "آتوا", "اذكروا", "اتبعوا", "استغفروا", "توبوا", "اصبروا", "اوفوا", "قولوا", "خذوا", "كلوا", "اشربوا", "انظروا", "اعملوا", "ادعوا", "اسجدوا", "اركعوا", "احسنوا", "اعدلوا", "كونوا", "آمنوا", "امنوا", "استعينوا", "وفوا", "أقيموا", "ءامنوا"
]);

function verseTokens(verse) {
  return (String(verse.arabic || "").match(/[\u0621-\u063a\u0641-\u064a\u0671]+/g) || []).map((raw) => ({ raw, key: normalize(raw) }));
}

function compactSourceText(text = "", maximum = 460) {
  const clean = String(text).replace(/\s+/g, " ").trim();
  if (clean.length <= maximum) return clean;
  const end = Math.max(clean.lastIndexOf(". ", maximum), clean.lastIndexOf("، ", maximum), clean.lastIndexOf("؛ ", maximum));
  const cut = end > maximum * 0.56 ? end + 1 : maximum;
  return `${clean.slice(0, cut).trim()} …`;
}

function primaryTafsirEntry(verse) {
  return tafsirEntries(verse).find((entry) => entry.source.language === "fa") || tafsirEntries(verse)[0] || null;
}

function sourceReference(entry) {
  return `${entry.source.title}، ${entry.source.author}، نسخهٔ ${entry.source.version}${entry.referenceRange ? `، بازهٔ ارجاع ${entry.referenceRange}` : ""}`;
}

function tafsirExcerptItems(verse, maximum = 360) {
  return tafsirEntries(verse).map((entry) => ({
    title: `خوانشِ منبع‌دار: ${entry.source.title}`,
    text: `«${compactSourceText(entry.text, maximum)}»`,
    evidence: sourceReference(entry),
    sourceUrl: entry.source.sourceUrl,
    evidenceKind: "tafsir-quotation",
  }));
}

function verseStructureObservations(verse) {
  const tokens = verseTokens(verse);
  const observations = [];
  const speech = tokens.find(({ key }) => ["قل", "قال", "قالوا", "قالت", "قيل"].includes(key));
  if (speech) observations.push({
    title: "قابِ گفتار در روایت",
    text: `فعلِ «${speech.raw}» در متن، رخدادِ گفتن/گفتار را نشان می‌دهد؛ گوینده و محتوای سخن را باید از ادامهٔ آیه و سیاق تعیین کرد.`,
    evidence: `شاهد عربی: ${speech.raw}`,
    evidenceKind: "discourse-marker",
  });
  const address = tokens.find(({ key }) => key === "یا" || key.startsWith("یاایها"));
  if (address) {
    const start = tokens.indexOf(address);
    const phrase = tokens.slice(start, start + 3).map((item) => item.raw).join(" ");
    observations.push({ title: "مخاطبِ آشکار", text: `آیه خطابِ صریحِ «${phrase}» دارد؛ دامنهٔ مخاطب را باید با همین ترکیب و سیاق خواند.`, evidence: `شاهد عربی: ${phrase}`, evidenceKind: "discourse-marker" });
  }
  const interrogative = tokens.find(({ key }) => ["هل", "كيف", "متى", "أين", "این"].includes(key) || /^ا(?:ت|ف|و|م|ن|ی|ذ|ل|ک|ج)/.test(key));
  if (interrogative) observations.push({ title: "ساختِ پرسشی", text: `نشانگرِ «${interrogative.raw}» پرسش را وارد آیه می‌کند. پرسش می‌تواند کارکردهای گوناگون داشته باشد؛ نوع آن را بدون قرینهٔ سیاقی قطعی نمی‌کنیم.`, evidence: `شاهد عربی: ${interrogative.raw}`, evidenceKind: "discourse-marker" });
  const contrast = tokens.find(({ key }) => ["بل", "لكن", "الا"].includes(key));
  if (contrast) observations.push({ title: "مرزبندی یا تقابل", text: `«${contrast.raw}» مرز یا تقابلی در جمله می‌سازد؛ دو سوی آن باید با هم خوانده شوند.`, evidence: `شاهد عربی: ${contrast.raw}`, evidenceKind: "discourse-marker" });
  return observations;
}

function directCommandItems(verse) {
  const tokens = verseTokens(verse);
  const found = tokens.filter(({ key }) => STUDY_COMMANDS.has(key));
  return [...new Set(found.map(({ raw, key }) => JSON.stringify({ raw, key })))].map((value) => JSON.parse(value)).map(({ raw, key }) => ({
    title: `امرِ صریحِ قابل بررسی: «${raw}»`,
    text: `این صورت را از نظرِ فعلِ امر، مخاطب و دامنه با سیاق و تفسیر بسنجید؛ تنها پس از این بررسی می‌توان دربارهٔ دلالتِ رفتاریِ آن داوری کرد. این خوانش به‌تنهایی فتوا یا قاعدهٔ عام نیست.`,

    evidence: `شاهد عربی: ${raw}`,
    evidenceKind: "provisional-imperative",
  }));
}

function studyItems(verse, kind) {
  const observations = verseStructureObservations(verse);
  const sources = tafsirExcerptItems(verse, kind === "notes" ? 420 : 360);
  if (kind === "notes") {
    const items = [...observations, ...sources.slice(0, 5)];
    return items.length ? items : [{
      title: "نیازمند خوانشِ منبع‌دار",
      text: "در آیه یا منابعِ ارجاع‌شده شاهدِ کافی برای افزودنِ نکته‌ای فراتر از ترجمه نیافتیم؛ این موضوع نیازمندِ بررسیِ بیشتر است.",
      evidence: `آیهٔ بررسی‌شده: ${verse.reference}`,
      evidenceKind: "unavailable",
    }];
  }
  if (kind === "messages") {
    // A message is not a translation paraphrase. Show verse-specific discourse cues and exact tafsir readings as candidates.
    const items = [...observations.map((item) => ({ ...item, title: `جهتِ ارتباطیِ قابل بررسی: ${item.title}` })), ...sources.slice(0, 5)];
    return items.length ? items : [{
      title: "پیامِ مستقل احراز نشد",
      text: "از متن و تفسیرهای بارگیری‌شده، پیامِ هدایتیِ مستقلی فراتر از ترجمه احراز نشد؛ برای پرهیز از نسبتِ بی‌شاهد، این بخش خالی می‌ماند.",
      evidence: `آیهٔ بررسی‌شده: ${verse.reference}`,
      evidenceKind: "unavailable",
    }];
  }
  if (kind === "principles") {
    const commands = directCommandItems(verse);
    return commands.length ? commands : [{
      title: "اصلِ زندگیِ مستقیم استخراج نشد",
      text: "در این آیه شاهدِ روشنی از فعلِ امر نیافتیم. این نتیجه دلالتِ اخلاقیِ آیه را نفی نمی‌کند؛ هر برداشت باید با متن، صرف، مخاطب و تفسیر سنجیده شود.",
      evidence: `متنِ عربی و ترجمهٔ ${verse.reference}؛ بررسیِ صرفی و سیاقیِ دقیق همچنان لازم است.`,
      evidenceKind: "unavailable",
    }];
  }
  return [];
}

function inlineStudyItems(items, label = "یافته") {
  const verified = items.filter((item) => !item.placeholder);
  const unavailable = items.filter((item) => item.placeholder);
  const list = verified.length ? `<ol class="inline-study-list">${verified.map((item, index) => `<li><b>${escapeHTML(label)} ${faNumber(index + 1)} · ${escapeHTML(item.title)}</b><span>${escapeHTML(item.text)}</span>${item.evidence ? `<small>${escapeHTML(item.evidence)}</small>` : ""}</li>`).join("")}</ol>` : "";
  const notices = unavailable.map((item) => `<aside class="study-unavailable"><b>${escapeHTML(item.title)}</b><p>${escapeHTML(item.text)}</p><small>${escapeHTML(item.evidence || "")}</small></aside>`).join("");
  return `${list}${notices}`;
}

function proposalContent(verse) {
  return `${verse.arabic} ${verse.persian}`;
}

function meaningfulProposalTokens(value) {
  const stop = new Set(["و", "در", "به", "از", "که", "را", "این", "آن", "است", "می", "شود", "برای", "اما", "هم", "من", "ما", "او", "اینکه"]);
  return [...new Set(normalize(value).split(" ").filter((token) => token.length >= 3 && !stop.has(token)))];
}

function validateVerseProposal(verse, claim, witness) {
  const content = proposalContent(verse);
  const cleanClaim = String(claim || "").trim();
  const cleanWitness = String(witness || "").trim();
  if (cleanClaim.length < 18) return { accepted: false, reason: "متن پیشنهاد را دست‌کم ۱۸ حرف بنویسید." };
  if (!cleanWitness || !normalize(content).includes(normalize(cleanWitness))) return { accepted: false, reason: "رد شد: شاهد دقیق در متن همین آیه، ترجمه یا تفسیرهای بارگیری‌شده پیدا نشد." };
  const evidenceTerms = new Set(meaningfulProposalTokens(content));
  const overlap = meaningfulProposalTokens(cleanClaim).filter((token) => evidenceTerms.has(token));
  if (!overlap.length) return { accepted: false, reason: "رد شد: متن پیشنهاد با شاهدهای همین آیه واژهٔ محتواییِ مشترک ندارد." };
  return { accepted: true, overlap };
}

const SURAH_RESEARCH_FIELD_LABELS = Object.freeze({
  overview: "نمای کلی و ایستگاه‌های خوانش",
  themes: "موضوعات و کلیدواژه‌ها",
  vocabulary: "مفردات و واژه‌های دشوار",
  reflections: "خوانش و پرسش‌های تأملی",
});

function proposalForm(verse, kind, researchField = "") {
  const labels = { notes: "نکته", messages: "پیام", principles: "اصل زندگی", research: "موضوع پژوهشی" };
  const label = labels[kind];
  const fieldLabel = SURAH_RESEARCH_FIELD_LABELS[researchField] || "";
  const accepted = state.verseProposals.filter((item) => item.verseId === verse.id && item.kind === kind
    && (item.researchField || "") === researchField);
  const saved = accepted.map((item, index) => {
    const isPublic = item.storage === "public";
    const isRemoteReceipt = item.storage === "remote";
    const delivery = isPublic
      ? "تأیید و به‌صورت عمومی منتشر شده"
      : isRemoteReceipt
        ? item.serverStatus === "approved"
          ? `به سرور ارسال و تأیید شده؛ حذف خودکار پس از ${faNumber(normalizeRetentionDays(item.retentionDays))} روز`
          : item.serverStatus === "rejected"
            ? `به سرور ارسال شده و رد شده؛ حذف خودکار پس از ${faNumber(normalizeRetentionDays(item.retentionDays))} روز`
            : `به سرور ارسال شده و در انتظار بازبینی است؛ حذف خودکار پس از ${faNumber(normalizeRetentionDays(item.retentionDays))} روز`
        : item.consentVersion === COMMUNITY_CONSENT_VERSION
          ? "با رضایت آنلاین در انتظار ارسال یا بازبینی"
          : "فقط روی همین دستگاه ذخیره شده";
    const sendButton = item.storage === "local" && state.communityConsent
      ? `<button type="button" data-send-verse-proposal="${escapeHTML(item.id)}">ارسالِ این پیشنهاد برای بازبینی</button>`
      : "";
    const deleteButton = isPublic
      ? ""
      : `<button type="button" data-delete-proposal="${escapeHTML(item.id)}">${isRemoteReceipt ? "حذف از سرور و این دستگاه" : "حذفِ این پیشنهاد"}</button>`;
    const deletionStatus = isPublic ? "" : `<output class="proposal-send-status" aria-live="polite"></output>`;
    const reportButton = isPublic ? communityReportButton("verse", item.id, item.verseId) : "";
    const fieldTag = item.researchField ? ` · ${escapeHTML(SURAH_RESEARCH_FIELD_LABELS[item.researchField] || item.researchField)}` : "";
    return `<article ${item.storage === "local" ? `data-local-proposal-id="${escapeHTML(item.id)}"` : ""}><b>${label} پیشنهادیِ کاربر ${faNumber(index + 1)}${fieldTag}</b><p>${escapeHTML(item.claim)}</p><small>شاهد: «${escapeHTML(item.witness)}»</small><small class="proposal-delivery-status">${delivery}</small><div class="proposal-card-actions">${reportButton}${isRemoteReceipt ? `<small>مدت انتخابی: ${faNumber(normalizeRetentionDays(item.retentionDays))} روز؛ پس از این مهلت از پایگاهِ پیشنهادها حذف می‌شود.</small>` : ""}${sendButton}${deletionStatus}${deleteButton}</div></article>`;
  }).join("");
  const claimLabel = kind === "research" ? "پیشنهاد یا پرسش پژوهشی" : "صورت‌بندی";
  const witnessLabel = kind === "research" ? "واژه یا عبارت دقیق از متن/ترجمهٔ همین آیه" : "شاهدِ دقیق از همین آیه";
  const fieldScope = researchField
    ? `<p class="research-field-scope">این پیشنهاد به «${escapeHTML(fieldLabel)}» در پروندهٔ سورهٔ ${faNumber(verse.surah)} وصل می‌شود. برای بازبینی، شاهدِ دقیق را از آیهٔ ${escapeHTML(verse.reference)} وارد کنید.</p>`
    : "";
  const fieldAttribute = researchField ? ` data-proposal-field="${escapeHTML(researchField)}"` : "";
  return `<section class="proposal-workspace"><h4>پیشنهادِ پژوهشگر: ${label}${fieldLabel ? ` · ${escapeHTML(fieldLabel)}` : ""}</h4><p>پیشنهاد پس از بررسیِ شاهد ثبت و تا تأییدِ مدیر منتشر نمی‌شود؛ پس از تأیید، حداکثر تا پایان مدت انتخابی نمایش داده می‌شود. پیش‌فیلتر، تأییدِ علمی را تضمین نمی‌کند.</p>${fieldScope}<p class="community-privacy-note">بدون رضایت آنلاین، پیشنهاد فقط روی همین دستگاه می‌ماند. <button class="inline-privacy-button" data-open-privacy type="button">جزئیات حریم خصوصی و انتخابِ ارسال</button></p>${saved ? `<div class="user-proposal-list">${saved}</div>` : ""}<output class="proposal-delete-status" aria-live="polite"></output><form data-proposal-form data-proposal-kind="${kind}" data-proposal-verse-id="${escapeHTML(verse.id)}"${fieldAttribute}><label>${claimLabel}<textarea name="claim" maxlength="1600" required></textarea></label><label>${witnessLabel}<input name="witness" maxlength="600" required></label><label>مدت نگهداریِ این پیشنهاد روی سرور<select name="retentionDays"><option value="30">۳۰ روز</option><option value="90">۹۰ روز</option><option value="365">۳۶۵ روز</option></select></label><small>پیشنهاد در پایگاه اصلی حداکثر تا مدت انتخابی می‌ماند؛ می‌توانید زودتر آن را از سرور و این دستگاه حذف کنید.</small><button type="submit">ثبتِ پیشنهاد</button><output class="proposal-status" aria-live="polite"></output></form></section>`;
}

function updateLocalVerseProposalActions() {
  $$('[data-local-proposal-id]').forEach((card) => {
    const id = card.dataset.localProposalId;
    if (!id) return;
    const proposal = state.verseProposals.find((item) => item.id === id && item.storage === "local");
    if (!proposal) {
      card.remove();
      return;
    }
    const delivery = card.querySelector(".proposal-delivery-status");
    if (delivery) {
      delivery.textContent = proposal.consentVersion === COMMUNITY_CONSENT_VERSION
        ? "با رضایت آنلاین در انتظار ارسال یا بازبینی"
        : "فقط روی همین دستگاه ذخیره شده";
    }
    let sendButton = card.querySelector("[data-send-verse-proposal]");
    const canSend = state.communityConsent && proposal.consentVersion !== COMMUNITY_CONSENT_VERSION;
    if (canSend && !sendButton) {
      sendButton = document.createElement("button");
      sendButton.type = "button";
      sendButton.dataset.sendVerseProposal = id;
      sendButton.textContent = "ارسالِ این پیشنهاد برای بازبینی";
      card.querySelector(".proposal-send-status")?.before(sendButton);
    } else if (!canSend && sendButton) {
      sendButton.remove();
    }
  });
}

function proposalScreenHost() {
  if (state.screen === "detail") return "#detail-panels";
  if (state.screen === "results") return "#verse-list";
  if (state.screen === "surah") return "#surah-panels";
  return "";
}

function rerenderProposalScreen() {
  if (state.screen === "detail") renderDetailPanel();
  else if (state.screen === "results") renderVerseList();
  else if (state.screen === "surah") renderSurah();
}

function refreshVisibleProposalUI() {
  const selector = proposalScreenHost();
  if (!selector) return;
  const drafts = [...$(selector).querySelectorAll("[data-proposal-form]")].map((form) => ({
    verseId: form.dataset.proposalVerseId,
    kind: form.dataset.proposalKind,
    researchField: form.dataset.proposalField || "",
    claim: form.querySelector('[name="claim"]')?.value || "",
    witness: form.querySelector('[name="witness"]')?.value || "",
    retentionDays: form.querySelector('[name="retentionDays"]')?.value || "30",
  }));
  rerenderProposalScreen();
  const nextHost = $(selector);
  drafts.forEach((draft) => {
    const form = [...nextHost.querySelectorAll("[data-proposal-form]")].find((item) =>
      item.dataset.proposalVerseId === draft.verseId && item.dataset.proposalKind === draft.kind
      && (item.dataset.proposalField || "") === draft.researchField,
    );
    if (!form) return;
    const claim = form.querySelector('[name="claim"]');
    const witness = form.querySelector('[name="witness"]');
    const retention = form.querySelector('[name="retentionDays"]');
    if (claim) claim.value = draft.claim;
    if (witness) witness.value = draft.witness;
    if (retention) retention.value = String(normalizeRetentionDays(draft.retentionDays));
  });
  updateLocalVerseProposalActions();
}

async function transmitVerseProposal(proposal) {
  if (!state.communityConsent || proposal.consentVersion !== COMMUNITY_CONSENT_VERSION) {
    throw new Error("برای ارسال آنلاین، ابتدا رضایتِ مشارکت را در سیاست حریم خصوصی روشن کنید.");
  }
  await ensureCommunityApiContract();
  if (!state.communityConsent || proposal.consentVersion !== COMMUNITY_CONSENT_VERSION) {
    throw new Error("رضایتِ مشارکت لغو شد؛ پیشنهاد فقط روی همین دستگاه باقی ماند.");
  }
  proposal.submissionId ||= globalThis.crypto?.randomUUID?.() || `verse-${Date.now()}-${Math.random().toString(36).slice(2)}`;
  persistVerseProposals();
  const response = await fetch(topicProposalApiUrl("proposals"), {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      submission_id: proposal.submissionId,
      verse_id: proposal.verseId,
      kind: proposal.kind,
      claim: proposal.claim,
      witness: proposal.witness,
      research_field: proposal.researchField || null,
      retention_days: normalizeRetentionDays(proposal.retentionDays),
    }),
  });
  const payload = await response.json().catch(() => ({}));
  if (!response.ok) throw new Error(payload.detail || "ثبتِ پیشنهاد برای بازبینی انجام نشد.");
  const receipt = {
    ...proposal,
    storage: "remote",
    serverId: payload.id,
    serverStatus: payload.status || "pending",
    deletionToken: payload.deletion_token,
    retentionDays: normalizeRetentionDays(payload.retention_days),
    expiresAt: payload.expires_at,
    submittedAt: proposal.submittedAt || new Date().toISOString(),
  };
  state.verseProposals = [receipt, ...state.verseProposals.filter((item) => item.id !== proposal.id)];
  persistVerseProposals();
  return payload;
}

async function submitVerseProposal(form) {
  const verseId = form.dataset.proposalVerseId;
  const verse = state.recordById.get(verseId)
    || (state.selected?.id === verseId ? state.selected : state.matches.find((item) => item.id === verseId));
  if (!verse) return;
  const status = form.querySelector(".proposal-status");
  const claim = form.querySelector("[name=claim]")?.value || "";
  const witness = form.querySelector("[name=witness]")?.value || "";
  const result = validateVerseProposal(verse, claim, witness);
  if (!result.accepted) { status.textContent = result.reason; status.dataset.status = "rejected"; return; }

  const proposal = {
    id: `local-${globalThis.crypto?.randomUUID?.() || `${Date.now()}-${Math.random().toString(36).slice(2)}`}`,
    verseId: verse.id,
    kind: form.dataset.proposalKind,
    researchField: form.dataset.proposalField || "",
    claim: claim.trim(),
    witness: witness.trim(),
    retentionDays: normalizeRetentionDays(form.querySelector('[name="retentionDays"]')?.value),
    storage: "local",
    ...(state.communityConsent ? { consentVersion: COMMUNITY_CONSENT_VERSION } : {}),
  };
  state.verseProposals.unshift(proposal);
  persistVerseProposals();
  form.reset();
  refreshVisibleProposalUI();
  const currentHostSelector = proposalScreenHost();
  const currentHost = currentHostSelector ? $(currentHostSelector) : null;
  const currentForm = [...(currentHost?.querySelectorAll("[data-proposal-form]") || [])].find((item) =>
    item.dataset.proposalVerseId === proposal.verseId && item.dataset.proposalKind === proposal.kind
    && (item.dataset.proposalField || "") === proposal.researchField,
  );
  const currentStatus = currentForm?.querySelector(".proposal-status");
  const reportStatus = (message) => {
    if (currentStatus) currentStatus.textContent = message;
    else status.textContent = message;
  };
  if (currentStatus) currentStatus.dataset.status = "accepted";
  if (!state.communityConsent) {
    reportStatus("پیشنهاد فقط روی همین دستگاه ذخیره شد؛ برای ارسال آنلاین، رضایتِ مشارکت را در سیاست حریم خصوصی روشن کنید.");
    return;
  }
  reportStatus("رضایت آنلاین فعال است؛ در حال فرستادن برای بازبینی…");
  try {
    const payload = await transmitVerseProposal(proposal);
    refreshVisibleProposalUI();
    const nextHostSelector = proposalScreenHost();
    const nextHost = nextHostSelector ? $(nextHostSelector) : null;
    const nextForm = [...(nextHost?.querySelectorAll("[data-proposal-form]") || [])].find((item) =>
      item.dataset.proposalVerseId === proposal.verseId && item.dataset.proposalKind === proposal.kind
      && (item.dataset.proposalField || "") === proposal.researchField,
    );
    const nextStatus = nextForm?.querySelector(".proposal-status");
    if (nextStatus) nextStatus.textContent = payload.message || "پیشنهاد برای بازبینی مدیر ثبت شد.";
  } catch (error) {
    reportStatus(`${error?.message || "ارسالِ پیشنهاد انجام نشد."} پیشنهاد روی همین دستگاه باقی ماند.`);
  }
}

async function sendLocalVerseProposal(id, button) {
  const card = button?.closest("[data-local-proposal-id]");
  const report = (message) => {
    const output = card?.querySelector(".proposal-send-status");
    if (output) output.textContent = message;
  };
  if (!state.communityConsent) {
    $("#privacy-dialog").showModal();
    $("#privacy-consent-status").textContent = "برای ارسالِ این پیشنهاد، رضایتِ مشارکت را روشن کنید.";
    return;
  }
  const proposal = state.verseProposals.find((item) => item.id === id && item.storage === "local");
  if (!proposal) return;
  proposal.consentVersion = COMMUNITY_CONSENT_VERSION;
  persistVerseProposals();
  if (button) button.disabled = true;
  try {
    const payload = await transmitVerseProposal(proposal);
    refreshVisibleProposalUI();
    const hostSelector = proposalScreenHost();
    const host = hostSelector ? $(hostSelector) : null;
    const form = [...(host?.querySelectorAll("[data-proposal-form]") || [])].find((item) =>
      item.dataset.proposalVerseId === proposal.verseId && item.dataset.proposalKind === proposal.kind
      && (item.dataset.proposalField || "") === (proposal.researchField || ""),
    );
    const output = form?.querySelector(".proposal-status");
    if (output) output.textContent = payload.message || "پیشنهاد برای بازبینی ثبت شد.";
  } catch (error) {
    report(`${error?.message || "ارسال انجام نشد."} پیشنهاد روی همین دستگاه باقی ماند.`);
    if (button) button.disabled = false;
  }
}

async function deleteVerseProposal(id, button) {
  const proposal = state.verseProposals.find((item) => item.id === id);
  if (!proposal) return;
  const report = (message) => {
    const output = button?.closest("article")?.querySelector(".proposal-send-status")
      || button?.closest(".proposal-workspace")?.querySelector(".proposal-delete-status");
    if (output) output.textContent = message;
  };
  if (proposal.storage === "remote") {
    if (button) button.disabled = true;
    report("در حال حذف پیشنهاد از سرور و این دستگاه…");
    try {
      await deleteServerSubmission("proposals/submissions", proposal.deletionToken);
    } catch (error) {
      report(error?.message || "حذف از سرور انجام نشد؛ کلید حذف روی همین دستگاه حفظ شد.");
      if (button) button.disabled = false;
      return;
    }
  }
  const deletedVerseId = proposal.verseId;
  const deletedKind = proposal.kind;
  const deletedResearchField = proposal.researchField || "";
  state.verseProposals = state.verseProposals.filter((item) => item.id !== id);
  persistVerseProposals();
  rerenderProposalScreen();
  const hostSelector = proposalScreenHost();
  const host = hostSelector ? $(hostSelector) : null;
  const form = [...(host?.querySelectorAll("[data-proposal-form]") || [])].find((item) =>
    item.dataset.proposalVerseId === deletedVerseId && item.dataset.proposalKind === deletedKind
    && (item.dataset.proposalField || "") === deletedResearchField,
  );
  const output = form?.closest(".proposal-workspace")?.querySelector(".proposal-delete-status");
  if (output) output.textContent = proposal.storage === "remote" ? "پیشنهاد از سرور و این دستگاه حذف شد." : "پیشنهادِ محلی حذف شد.";
}

function proposalStatusLabel(status) {
  return ({ pending: "در انتظار بازبینی", approved: "تأییدشده و منتشرشده", rejected: "ردشده" })[status] || "وضعیت نامشخص";
}

function renderAdminProposals(items) {
  const host = $("#admin-proposals");
  if (!items.length) { host.innerHTML = '<p class="empty-state">پیشنهادی برای بازبینی نیست.</p>'; return; }
  const labels = { notes: "نکته", messages: "پیام", principles: "اصل زندگی", research: "موضوع پژوهشی" };
  host.innerHTML = items.map((item) => {
    const fieldLabel = item.research_field ? ` · ${SURAH_RESEARCH_FIELD_LABELS[item.research_field] || item.research_field}` : "";
    return `<article class="admin-proposal" data-admin-proposal-id="${escapeHTML(item.id)}"><header><b>${escapeHTML(item.verse_id)} · ${labels[item.kind] || escapeHTML(item.kind)}${escapeHTML(fieldLabel)}</b><small>${proposalStatusLabel(item.status)} · ${escapeHTML(item.submitted_at || "")}</small></header><label>متن<textarea name="claim" maxlength="1600">${escapeHTML(item.claim)}</textarea></label><label>شاهد از همان آیه<input name="witness" maxlength="600" value="${escapeHTML(item.witness)}" /></label><label>وضعیت<select name="status"><option value="pending" ${item.status === "pending" ? "selected" : ""}>در انتظار</option><option value="approved" ${item.status === "approved" ? "selected" : ""}>تأیید و انتشار</option><option value="rejected" ${item.status === "rejected" ? "selected" : ""}>رد</option></select></label><div class="admin-actions"><button type="button" data-admin-save>ذخیرهٔ اصلاح</button><button type="button" class="danger-button" data-admin-delete>حذف</button></div></article>`;
  }).join("");
}

async function loadAdminProposals() {
  const token = $("#admin-token").value.trim() || sessionStorage.getItem(ADMIN_TOKEN_KEY) || "";
  const status = $("#admin-status");
  if (!token) { status.textContent = "اطلاعاتِ ورودِ مدیر را وارد کنید."; return; }
  try {
    const response = await fetch(topicProposalApiUrl("admin/proposals"), { headers: { Authorization: `Bearer ${token}` }, cache: "no-store" });
    const payload = await response.json();
    if (!response.ok) throw new Error("اطلاعاتِ ورودِ مدیر تأیید نشد.");
    sessionStorage.setItem(ADMIN_TOKEN_KEY, token);
    $("#admin-token").value = token;
    renderAdminProposals(payload.proposals || []);
    status.textContent = `تعداد پیشنهادها: ${faNumber((payload.proposals || []).length)}؛ مواردِ تأییدشده برای کاربران منتشر می‌شوند.`;
  } catch { status.textContent = "ارتباط برقرار نشد؛ دوباره تلاش کنید."; }
}

async function moderateAdminProposal(card, remove = false) {
  const id = card.dataset.adminProposalId;
  const token = sessionStorage.getItem(ADMIN_TOKEN_KEY) || $("#admin-token").value.trim();
  const status = $("#admin-status");
  try {
    const response = await fetch(topicProposalApiUrl(`admin/proposals/${encodeURIComponent(id)}`), {
      method: remove ? "DELETE" : "PATCH",
      headers: { Authorization: `Bearer ${token}`, ...(remove ? {} : { "Content-Type": "application/json" }) },
      ...(remove ? {} : { body: JSON.stringify({ claim: card.querySelector('[name="claim"]').value, witness: card.querySelector('[name="witness"]').value, status: card.querySelector('[name="status"]').value }) }),
    });
    const payload = await response.json();
    if (!response.ok) throw new Error("ذخیرهٔ تغییرات انجام نشد.");
    status.textContent = remove ? "پیشنهاد حذف شد." : "اصلاح و وضعیت ذخیره شد.";
    await Promise.all([loadAdminProposals(), refreshPublicProposals()]);
    if (state.screen === "detail") renderDetailPanel(); else renderVerseList();
  } catch { status.textContent = "ارتباط برقرار نشد؛ دوباره تلاش کنید."; }
}

function renderAdminTopicProposals(items) {
  const host = $("#admin-topic-proposals");
  if (!items.length) {
    host.innerHTML = '<p class="empty-state">پیشنهادِ موضوعی برای بازبینی نیست.</p>';
    return;
  }
  host.innerHTML = items.map((item) => `<article class="admin-proposal admin-topic-proposal" data-admin-topic-proposal-id="${escapeHTML(item.id)}"><header><b>${faNumber((item.topics || []).length)} موضوعِ پیشنهادی</b><small>${proposalStatusLabel(item.status)} · ${escapeHTML(item.submitted_at || "")}</small></header><ol>${(item.topics || []).map((topic) => `<li>${escapeHTML(topic)}</li>`).join("")}</ol><label>وضعیتِ نمایش<select name="status"><option value="pending" ${item.status === "pending" ? "selected" : ""}>در انتظار بازبینی</option><option value="approved" ${item.status === "approved" ? "selected" : ""}>تأیید و افزودن به بانک</option><option value="rejected" ${item.status === "rejected" ? "selected" : ""}>رد</option></select></label><div class="admin-actions"><button type="button" data-admin-topic-save>ذخیرهٔ وضعیت</button><button type="button" class="danger-button" data-admin-topic-delete>حذف</button></div></article>`).join("");
}

async function loadAdminTopicProposals() {
  const token = $("#admin-token").value.trim() || sessionStorage.getItem(ADMIN_TOKEN_KEY) || "";
  const status = $("#admin-topic-status");
  if (!token) {
    status.textContent = "ابتدا اطلاعاتِ ورودِ مدیر را وارد کنید و وارد بخشِ بازبینی شوید.";
    return;
  }
  try {
    const response = await fetch(topicProposalApiUrl("admin/topic-proposals"), { headers: { Authorization: `Bearer ${token}` }, cache: "no-store" });
    const payload = await response.json();
    if (!response.ok) throw new Error("دریافتِ پیشنهادهای موضوعی انجام نشد.");
    renderAdminTopicProposals(payload.proposals || []);
    status.textContent = `پیشنهادهای موضوعی: ${faNumber((payload.proposals || []).length)}؛ فقط مواردِ تأییدشده در بانکِ عمومی نمایش داده می‌شوند.`;
  } catch {
    status.textContent = "ارتباط برقرار نشد؛ دوباره تلاش کنید.";
  }
}

async function moderateAdminTopicProposal(card, remove = false) {
  const id = card.dataset.adminTopicProposalId;
  const token = sessionStorage.getItem(ADMIN_TOKEN_KEY) || $("#admin-token").value.trim();
  const status = $("#admin-topic-status");
  try {
    const response = await fetch(topicProposalApiUrl(`admin/topic-proposals/${encodeURIComponent(id)}`), {
      method: remove ? "DELETE" : "PATCH",
      headers: { Authorization: `Bearer ${token}`, ...(remove ? {} : { "Content-Type": "application/json" }) },
      ...(remove ? {} : { body: JSON.stringify({ status: card.querySelector('[name="status"]').value }) }),
    });
    const payload = await response.json();
    if (!response.ok) throw new Error("ذخیرهٔ وضعیت انجام نشد.");
    status.textContent = remove ? "پیشنهادِ موضوعی حذف شد." : "وضعیتِ پیشنهاد ذخیره شد.";
    await loadAdminTopicProposals();
    await refreshApprovedTopicProposals();
  } catch {
    status.textContent = "ارتباط برقرار نشد؛ دوباره تلاش کنید.";
  }
}

function quranicAnchorTerms(verse, maximum = 8) {
  const stop = new Set(["و", "فی", "في", "من", "عن", "على", "الى", "إلى", "ان", "أن", "ما", "لا", "لم", "لن", "قد", "هو", "هي", "هم", "هن", "هذا", "هذه", "ذلك", "الذي", "التي", "الذين", "كان", "كانت", "قال", "قالوا", "قل"]);
  const seen = new Set();
  return verseTokens(verse).filter(({ key }) => {
    if (key.length < 3 || stop.has(key) || seen.has(key)) return false;
    seen.add(key);
    return true;
  }).slice(0, maximum);
}

function anchorDistribution(token) {
  const key = token.key;
  const count = state.corpus.reduce((total, record) => total + (record.arabicNormalized.split(" ").includes(key) ? 1 : 0), 0);
  return { token: token.raw, count };
}

function reviewedStudyFor(verse) {
  return state.verseStudies?.[verse.id] || null;
}

function reviewedStudySources(annotation, verse) {
  return (annotation.sources || [])
    .map((id) => state.tafsirRegistry.find((source) => source.id === id))
    .filter((source) => source && !source.excludeFromSurahs?.includes(verse.surah));
}

function reviewedStudyField(verse, field) {
  const annotation = reviewedStudyFor(verse);
  if (!annotation || !annotation[field]) return "";
  const value = annotation[field];
  const sourceLine = reviewedStudySources(annotation, verse).map((source) => `<span>${escapeHTML(source.title)} · ${escapeHTML(source.author)} · نسخهٔ ${escapeHTML(source.version)}</span>`).join("");
  if (field === "framework") {
    const cards = [["izutsu", "ایزوتسو: پیوندِ واژه‌ها و جهان‌بینی"], ["fillmore", "فیلمور: قاب و نقش‌های صحنه"], ["cognitive", "معناشناسی شناختی: طرح‌واره و نگاشت"]];
    return `<p class="reviewed-badge">تحلیلِ تحریریِ آیه · ${escapeHTML(annotation.status)}</p><div class="semantic-model-grid">${cards.map(([key,title]) => { const model=value[key]; return `<section class="semantic-model-card"><h4>${title}</h4><p><b>شاهد از آیه:</b> ${escapeHTML(model.input)}</p><p><b>خوانش:</b> ${escapeHTML(model.operation)}</p><p><b>معنا/اثر ارتباطی:</b> ${escapeHTML(model.meaning)}</p><p><b>حدودِ برداشت:</b> ${escapeHTML(model.limit)}</p>${model.cite ? `<small>منبعِ این رویکرد: ${escapeHTML(model.cite)}</small>` : ""}</section>`; }).join("")}</div><div class="reviewed-sources">${sourceLine}</div>`;
  }
  const label = { notes: "نکته", messages: "پیام", principles: "اصلِ زندگی", foundations: "مبنای خوانش", quran: "نسبت با قرآن", thematic: "پیوند موضوعی", context: "پیوند سیاقی", network: "هم‌نشینیِ واژگانی" }[field] || "یافته";
  const entries = Array.isArray(value) ? value : [];
  const list = entries.length ? `<ol class="inline-study-list">${entries.map((item,index) => `<li><b>${label} ${faNumber(index+1)}${item.level ? ` · ${escapeHTML(item.level)}` : ""}</b><span>${escapeHTML(item.text || item.relation || "")}</span>${item.relationType ? `<small>نوعِ پیوند/شاهد: ${escapeHTML(item.relationType)}</small>` : ""}${item.evidence ? `<small>شاهد/مبنا: ${escapeHTML(item.evidence)}</small>` : ""}${item.reference ? (item.verseId ? `<button class="related-verse" type="button" data-related-id="${escapeHTML(item.verseId)}">${escapeHTML(item.reference)} · بازکردنِ موضع</button>` : `<small>آیهٔ پیوندی: ${escapeHTML(item.reference)}</small>`) : ""}${item.limit ? `<small>حدّ پیوند: ${escapeHTML(item.limit)}</small>` : ""}</li>`).join("")}</ol>` : "";
  return `<p class="reviewed-badge">تحلیلِ تحریریِ آیه · ${escapeHTML(annotation.status)}</p>${list}<div class="reviewed-sources">${sourceLine}</div>`;
}

function inlineStudyBody(verse, tab) {
  const curated = reviewedStudyField(verse, tab);
  if (curated) return curated;
  const distributions = evidenceDistribution(verse);
  const witness = verse.evidence.map((item) => `${item.label} (${item.source})`).join("، ");
  const notes = studyItems(verse, "notes").slice(0, 7);
  const messages = studyItems(verse, "messages").slice(0, 7);
  const principles = studyItems(verse, "principles").slice(0, 20);
  const anchors = quranicAnchorTerms(verse, 6).map(anchorDistribution);
  const panels = {
    notes: `<p class="inline-study-intro">نکته‌ها با توجه به عبارت‌های آیه و شرح‌های تفسیریِ یادشده طرح شده‌اند؛ نقلِ مفسر با تحلیلِ پژوهشگر یکی نیست و منبع هر نقل کنار آن آمده است.</p>${inlineStudyItems(notes, "نکته")}${proposalForm(verse, "notes")}`,
    messages: `<p class="inline-study-intro">پیامِ آیه باید به عبارت‌ها و سیاق یا تفسیرِ منبع‌دار تکیه داشته باشد؛ دیدگاهِ مفسر از برداشتِ پژوهشگر جدا شده است.</p>${inlineStudyItems(messages, "پیام / خوانشِ منبع")}${proposalForm(verse, "messages")}`,
    principles: `<p class="inline-study-intro">هر اصلِ رفتاری را با صورتِ فعل، مخاطب، قید و سیاقِ آیه بسنجید؛ از تعمیمِ بی‌شاهد بپرهیزید.</p>${inlineStudyItems(principles, "اصلِ نیازمندِ بازبینی")}${proposalForm(verse, "principles")}`,
    foundations: `<p class="inline-study-intro">این واژه‌ها سرنخ‌هایی برای آغازِ پژوهش‌اند، نه نتیجهٔ قطعی؛ بسامد به‌تنهایی معنای واژه را تعیین نمی‌کند.</p>${inlineStudyItems(anchors.map((item) => ({ title: `واژهٔ کلیدی «${item.token}»`, text: `این صورت در ${faNumber(item.count)} آیه دیده می‌شود؛ برای فهمِ نقشِ آن، کاربردهای سیاقی و شرحِ تفاسیر را مقایسه کنید.`, evidence: `شاهد عربیِ همین آیه: ${item.token}` })), "واژه")}`,
    framework: `<p class="inline-study-intro">سه رویکردِ معناشناختی از زاویه‌های گوناگون به همین آیه می‌نگرند.</p>${semanticModelCards(verse)}`,
    thematic: detailPanelThematic(verse),
    context: detailPanelContext(verse),
    network: detailPanelNetwork(verse),
  };
  const draftNotice = `<p class="reading-notice draft-study-notice">این خوانش، نقطهٔ آغازِ پژوهش است و هنوز بررسیِ تحریریِ ویژهٔ همین آیه نیست. نقل‌ها و شاهدها را با منابع بسنجید و نتیجهٔ قطعی نگیرید.</p>`;
  return `${draftNotice}${panels[tab] || panels.notes}`;
}

function inlineStudyContent(verse, tab) {
  return `<div class="inline-study-content" data-inline-study="${escapeHTML(tab)}">${inlineStudyBody(verse, tab)}<button class="inline-open-detail" type="button" data-open-verse="${escapeHTML(verse.id)}">پروندهٔ کامل آیه، سیاق و تفاسیر ←</button></div>`;
}

function verseCard(verse) {
  const primaryEvidence = verse.evidence.slice(0, 2).map((item) => `${item.label} · ${item.source}`).join("، ");
  return `<article class="verse-card" data-verse-id="${escapeHTML(verse.id)}">
    <button class="verse-open" type="button" data-open-verse="${escapeHTML(verse.id)}">
      <span class="verse-head"><span class="verse-reference">${escapeHTML(verse.reference)}</span></span>
      <span class="verse-arabic" lang="ar" dir="rtl">${escapeHTML(verse.arabic)}</span>
      <span class="verse-persian">${escapeHTML(verse.persian)}</span>
      <span class="verse-match"><b>مسیر ورود:</b> ${escapeHTML(primaryEvidence)} <i class="open-cue" aria-hidden="true">←</i></span>
    </button>
  </article>`;
}

function emptyLayerNotice() {
  const topicName = state.concept?.title || state.query;
  if (state.filter === "equivalent") {
    const equivalents = state.terms.filter((term) => term.type === "equivalent");
    const body = equivalents.length
      ? `برای «${topicName}» با این برابرهای قرآنی آیه‌ای پیدا نشد؛ واژه‌ای نزدیک یا صورتِ دیگری را هم بیازمایید.`
      : `برای «${topicName}» برابرِ قرآنیِ مشخصی در دست نیست؛ می‌توانید صورتِ عربیِ دیگری وارد کنید یا یکی از موضوع‌های پیشنهادی را برگزینید.`;
    return `<section class="layer-notice"><p class="eyebrow">برابرهای قرآنی</p><h3>آیه‌ای با این عبارت پیدا نشد.</h3><p>${escapeHTML(body)}</p><p>برای مطالعهٔ آیه، متن و سیاقِ آن را باز کنید؛ برای گسترشِ موضوع، یکی از مسیرهای واژگانی را برگزینید.</p></section>`;
  }
  if (state.filter === "related") {
    const related = state.terms.filter((term) => term.type === "related");
    const body = related.length
      ? `برای «${topicName}» در جست‌وجوی حاضر آیهٔ هم‌شاهدی پیدا نشد.`
      : `برای «${topicName}» پیوندِ معناییِ مستندی در دست نیست؛ از نسبت‌دادنِ رابطهٔ بی‌شاهد پرهیز کنید.`;
    return `<section class="layer-notice"><p class="eyebrow">پیوندهای معنایی</p><h3>پیوندِ بی‌شاهد پیشنهاد نمی‌شود.</h3><p>${escapeHTML(body)}</p><p>برای ادامه، در فهرستِ موضوعات، واژه‌ها و مسیرهای نزدیک را بررسی کنید.</p></section>`;
  }
  return `<section class="layer-notice"><p class="eyebrow">نتیجه‌ای در این لایه نیست</p><h3>دامنهٔ جست‌وجو را بررسی کنید.</h3><p>می‌توانید یک صورت عربی، کلیدواژهٔ دقیق یا مسیر موضوعی دیگر وارد کنید.</p></section>`;
}

function renderVerseList() {
  const filtered = resultsByFilter();
  const visible = filtered.slice(0, state.shown);
  const list = $("#verse-list");
  if (!visible.length) {
    list.innerHTML = emptyLayerNotice();
  } else {
    list.innerHTML = visible.map(verseCard).join("");
  }
  $("#result-progress").textContent = `${faNumber(visible.length)} از ${faNumber(filtered.length)} آیه · ${faNumber(new Set(state.matches.map((item) => item.surah)).size)} سوره در نتایج این جست‌وجو`;
  const loadMore = $("#load-more");
  loadMore.hidden = visible.length >= filtered.length;
  if (!loadMore.hidden) loadMore.textContent = `نمایش ${faNumber(Math.min(PAGE_SIZE, filtered.length - visible.length))} آیهٔ بعدی`;
}

function openVerse(id, shouldNavigate = true) {
  const verse = state.matches.find((item) => item.id === id);
  if (!verse) return;
  state.detailReturnScreen = state.screen === "network" ? "network" : "results";
  state.selected = verse;
  state.detailTab = "all";
  renderDetail();
  if (shouldNavigate) navigate("detail", id);
}

function getContext(verse) {
  return [-1, 0, 1].map((delta) => state.recordById.get(`${verse.surah}:${verse.ayah + delta}`)).filter(Boolean);
}

function evidencePills(evidence) {
  return evidence.map((item) => `<span class="evidence-pill ${item.type === "related" ? "related" : ""}">${escapeHTML(typeLabel(item.type))}: ${escapeHTML(item.label)} · ${escapeHTML(item.source)}</span>`).join("");
}

function renderDetail() {
  const verse = state.selected;
  if (!verse) return;
  const backButton = $("#detail-back");
  if (backButton) {
    const returnToNetwork = state.detailReturnScreen === "network";
    backButton.dataset.go = returnToNetwork ? "network" : "results";
    backButton.textContent = returnToNetwork ? "← بازگشت به هم‌نشینیِ واژه‌ها" : "← فهرست آیه‌ها";
  }
  $("#detail-reference").textContent = `${verse.reference} · ${verse.revelation}`;
  $("#detail-title").textContent = verse.arabic;
  $("#detail-persian").textContent = verse.persian;
  const translation = state.translationMeta || {};
  const sourceLink = translation.sourceUrl
    ? `<a id="detail-translation-link" href="${escapeHTML(translation.sourceUrl)}" target="_blank" rel="noopener noreferrer">صفحهٔ رسمی ترجمه</a>`
    : "";
  const termsLink = translation.termsUrl
    ? `<a href="${escapeHTML(translation.termsUrl)}" target="_blank" rel="noopener noreferrer">شرایط بازنشر</a>`
    : "";
  $("#detail-translation-credit").innerHTML = `ترجمهٔ فارسی: ${escapeHTML(translation.translatorFa || "محمدمهدی فولادوند")} · ${escapeHTML(translation.id || "fa.fooladvand")} · ${sourceLink} ${termsLink}`;
  $("#detail-evidence").innerHTML = evidencePills(verse.evidence);
  updateSaveButton();
  $$("#detail-screen [data-detail-tab]").forEach((button) => {
    // فیلدِ «کاربست امروز» برای همهٔ آیاتِ سورهٔ حمد (۱:۱–۷) به درخواستِ بازبینی حذف شده است.
    button.hidden = button.dataset.detailTab === "application";
    const active = button.dataset.detailTab === state.detailTab;
    button.classList.toggle("active", active);
    button.setAttribute("aria-selected", String(active));
  });
  renderDetailPanel();
}

function promptsForVerse() {
  return state.concept?.prompts || [
    "فاعل، مخاطب و قیدهای آیه را از خود متن جدا کنید.",
    "پیش از نتیجه‌گیری، آیه‌های پیش و پس را بخوانید.",
  ];
}

function tafsirEntries(verse) {
  return state.tafsirSources.filter((source) => !source.excludeFromSurahs?.includes(verse.surah)).map((source) => {
    const surah = String(verse.surah);
    const ayah = String(verse.ayah);
    const direct = source.verses?.[surah]?.[ayah];
    const contentId = source.ayahMapping?.[surah]?.[ayah];
    const entry = direct || source.contents?.[String(contentId)];
    return entry?.text ? { source, text: entry.text, footnotes: entry.footnotes || "", referenceRange: entry.referenceRange || "" } : null;
  }).filter(Boolean);
}

function tafsirCitation(source) {
  return `${source.title}، ${source.author}، نسخهٔ ${source.version}، ${source.source}`;
}

function sourceEvidenceNotice(verse) {
  const entries = tafsirEntries(verse);
  return entries.length ? `<p class="source-availability">برای این آیه ${faNumber(entries.length)} متنِ تفسیریِ منبع‌دار در دسترس است؛ هنگام نتیجه‌گیری، آن‌ها را در بخشِ «منابع تفسیری آیه» با انتسابِ کامل مقایسه کنید.</p>` : "";
}

function tenMajorTafsirLinks(verse) {
  const collection = state.tafsirCatalog.find((item) => item.id === "ten-major-tafsirs");
  if (!collection?.items?.length) return "";
  const groups = [
    { tradition: "شیعهٔ امامیه", label: "تفسیرهای شیعهٔ امامیه" },
    { tradition: "اهل‌سنت", label: "تفسیرهای اهل‌سنت" },
  ].map((group) => {
    const items = collection.items.filter((item) => item.tradition === group.tradition);
    return { title: `${group.label} (${faNumber(items.length)})`, items };
  });
  const total = collection.items.length;
  return `<section class="tafsir-catalog"><p class="eyebrow">متون کامل در منبع اصلی</p><h3>${faNumber(total)} تفسیر جامع منتخب؛ پیوندِ مطالعه برای آیهٔ ${faNumber(verse.surah)}:${faNumber(verse.ayah)}</h3><p class="reading-notice">این پیوندها متنِ میزبانی‌شده را در کتابخانه باز می‌کنند و متن را در قرآن پژوهه بازنشر نمی‌کنند. لینک‌های آیه‌محور فقط برای آثاری است که مقصدِ آن آیه بررسی شده؛ در سایر موارد، صفحهٔ آغاز کتاب باز می‌شود و باید از فهرست یا جست‌وجوی کتابخانه استفاده کرد. پیوند به‌تنهایی مجوزِ بازنشر یا استفادهٔ تجاری نیست.</p>${groups.map((group) => `<div class="tafsir-catalog-collection"><h4>${escapeHTML(group.title)}</h4><div class="tafsir-catalog-grid">${group.items.map((item) => {
    const template = String(item.verseUrlTemplate || "");
    const verseUrl = template.replaceAll("{surah}", encodeURIComponent(String(verse.surah))).replaceAll("{ayah}", encodeURIComponent(String(verse.ayah)));
    const safeVerseUrl = /^https?:\/\//i.test(verseUrl) ? verseUrl : "";
    const libraryUrl = /^https?:\/\//i.test(String(item.libraryUrl || "")) ? item.libraryUrl : "";
    return `<article class="tafsir-catalog-card"><h4>${escapeHTML(item.title)}</h4><p>${escapeHTML(item.author)}</p><small>${escapeHTML(item.tradition)} · ${escapeHTML(item.language)} · ${escapeHTML(item.era || "")}</small><span class="catalog-method">${escapeHTML(item.method || "")}</span><b>برای مطالعهٔ متن، منبع را دنبال کنید</b>${safeVerseUrl ? `<a class="catalog-source-link" href="${escapeHTML(safeVerseUrl)}" target="_blank" rel="noopener noreferrer">مطالعهٔ آیهٔ ${faNumber(verse.surah)}:${faNumber(verse.ayah)} ↗</a>` : ""}${libraryUrl ? `<a class="catalog-source-link" href="${escapeHTML(libraryUrl)}" target="_blank" rel="noopener noreferrer">مطالعهٔ متن در کتابخانهٔ مدرسهٔ فقاهت ↗</a>` : ""}</article>`;
  }).join("")}</div></div>`).join("")}</section>`;
}

function tafsirCatalogCards() {
  const requested = state.tafsirCatalog.find((collection) => collection.id === "requested-comparative");
  if (!requested?.items?.length) return "";
  return `<section class="tafsir-catalog"><p class="eyebrow">فهرستِ مقایسه‌ایِ درخواستی</p><h3>${escapeHTML(requested.title)}</h3><p class="reading-notice">وضعیتِ هر اثر جداگانه آمده است؛ هیچ متنی بدونِ انتساب یا نسخهٔ روشن به آیه نسبت داده نمی‌شود.</p><div class="tafsir-catalog-grid">${requested.items.map((item) => `<article class="tafsir-catalog-card"><h4>${escapeHTML(item.title)}</h4><p>${escapeHTML(item.author)}</p><small>${escapeHTML(item.language)} · ${escapeHTML(item.era || "")}</small><b>${item.status === "available" ? "متن در دسترس است" : item.status === "needs-permission" ? "نیازمند اجازهٔ بازنشر" : item.status === "excerpt-only" ? "گزیدهٔ منسوب؛ متن کامل در دسترس نیست" : "نیازمند نسخهٔ محقق و بازبینی‌شده"}</b><span>${item.status === "available" ? "متنِ آیه‌به‌آیه را در پروندهٔ تفاسیر همین آیه ببینید." : item.status === "excerpt-only" ? "برای نقلِ مستقیم، نسخهٔ منبع را بررسی کنید؛ در این‌جا فقط خلاصهٔ منسوب آمده است." : "متنِ این اثر در این مجموعه فراهم نشده است."}</span><em>${escapeHTML(item.basis)}</em></article>`).join("")}</div></section>`;
}

const QURANIC_RESEARCH_LENSES = [
  { terms: ["هدى", "ضلل", "حق", "بين", "علم"], title: "معنای واژه در قرآن", question: "این صورتِ واژه در کدام آیه‌های دیگر آمده و در هر سیاق چه تفاوتی دارد؟ ساختِ واژه و بافت را جدا بررسی کنید؛ هم‌ریشه‌بودن به‌تنهایی یکی‌بودن معنا را ثابت نمی‌کند." },
  { terms: ["قال", "يقول", "قول", "يا", "إن", "ألا"], title: "گفتار و مخاطب", question: "گوینده، مخاطب و مرزِ نقلِ قول را از کدام نشانه‌های آیه می‌توان شناخت؟ آن‌ها را با آیاتِ پیرامون و تفسیرهای ارجاع‌دار بسنجید." },
  { terms: ["مثل", "كأن", "نور", "ظلمات", "قلب", "يد"], title: "تصویر و بیان", question: "چه تصویری در خودِ آیه آمده و مفسران آن را چگونه توضیح داده‌اند؟ تصویرِ بیانی را از واقعیتِ مادی جدا نگه دارید." },
  { terms: ["كتاب", "آية", "آيات", "رسول", "نبي", "هدى"], title: "پیوند آیات قرآن", question: "آیاتِ هم‌واژه را همراه سیاقشان مقایسه کنید. آیا پیوندِ لفظی برای یکی‌دانستنِ معنا کافی است؟ هر موضع را جداگانه با تفسیرش بخوانید." },
  { terms: ["قرأ", "كتاب", "كتب", "تنزيل", "نزل"], title: "قرائت و نوشتار قرآن", question: "اگر منبعی اختلافِ قرائت یا رسم را در این آیه ثبت کرده، صورت‌ها و ارجاع‌ها را مقایسه کنید؛ بدونِ شاهدِ معتبر، اختلافِ تازه‌ای فرض نکنید." },
  { terms: ["ترجم", "عرب", "عجم", "بيّن", "أعجمي", "قول"], title: "بررسی ترجمه‌ها", question: "ترجمه‌های فارسی این واژه را چگونه برگردانده‌اند؟ معنای واژه را از توضیحِ مفسر و افزودهٔ مترجم جدا کنید." },
];

function detailPanelResearch(verse) {
  const dossier = detailPanelDossier(verse, "research");
  if (dossier) return dossier;
  const annotation = reviewedStudyFor(verse) || {};
  const curated = (annotation.research || []).map((item) => `<li><b>موضوع پژوهشی: ${escapeHTML(item.title)}</b><p>${escapeHTML(item.question)}</p><small>پایهٔ پیشنهادی: ${escapeHTML(item.evidence)}</small></li>`).join("");
  const tokens = [...new Set(verseTokens(verse).filter((token) => token.key.length >= 3).map((token) => JSON.stringify(token)))].map((item) => JSON.parse(item)).slice(0, 4);
  const lexical = tokens.map((token) => {
    const matches = state.corpus.filter((record) => record.arabicNormalized.split(" ").includes(token.key));
    const refs = matches.slice(0, 5).map((record) => record.reference).join("، ");
    return `<li><b>پرسش دربارهٔ واژهٔ «${escapeHTML(token.raw)}»</b><p>این صورتِ واژه در ${faNumber(matches.length)} آیه دیده می‌شود. با مقایسهٔ سیاقِ مواضعِ ${escapeHTML(refs || verse.reference)}، چه تفاوت‌هایی در کاربردِ آن آشکار می‌شود؟ شمارشِ صورتِ واژه، جای بررسیِ ریشه و ساختِ صرفی را نمی‌گیرد.</p><small>شاهد: متنِ عربیِ ${escapeHTML(verse.reference)}؛ مواضعِ دیگر را نیز با سیاق بخوانید.</small></li>`;
  }).join("");
  const thematicItems = (annotation.thematic || []).slice(0, 3).map((item) => `<li><b>مقایسهٔ موضوعی با ${escapeHTML(item.reference || "موضع مرتبط")}</b><p>${escapeHTML(item.relation || "پیوند پیشنهادی در پروندهٔ تحریری")}</p><small>پرسش پژوهشی: این پیوند بر اشتراک واژه، سیاق یا تفسیر استوار است؟ دو موضع را جداگانه بخوانید و نوع شاهد را مشخص کنید.</small></li>`).join("");
  const contextItems = (annotation.context || []).slice(0, 2).map((item) => `<li><b>خوانش سیاقی با ${escapeHTML(item.reference || "آیات پیرامون")}</b><p>${escapeHTML(item.relation || "پیوند سیاقیِ ثبت‌شده")}</p><small>پرسش پژوهشی: تغییر مخاطب، موضوع یا ساختار گفتار در این بازه چه اثری بر خوانش آیه می‌گذارد؟</small></li>`).join("");
  const sources = tafsirEntries(verse);
  const sourceQuestion = sources.length >= 2 ? `<li><b>پژوهش تطبیقی در خوانش مفسران</b><p>${sources.map((entry) => escapeHTML(entry.source.title)).join(" و ")} را در شرح همین آیه کنار هم بگذارید. کدام واژه یا گزاره را برجسته می‌کنند و کجا اختلاف روش دارند؟</p><small>${sources.map((entry) => `${escapeHTML(entry.source.title)}، نسخه ${escapeHTML(entry.source.version)}`).join("؛ ")}</small></li>` : "";
  const keys = new Set(tokens.map((token) => token.key));
  const quranic = QURANIC_RESEARCH_LENSES.filter((lens) => lens.terms.some((term) => [...keys].some((key) => key.includes(normalize(term))))).slice(0, 2).map((lens) => {
    const matchedToken = tokens.find((token) => lens.terms.some((term) => token.key.includes(normalize(term))));
    return `<li><b>پرسشِ قرآنی: ${escapeHTML(lens.title)}</b><p>${escapeHTML(lens.question)}</p><small>این پرسش از واژهٔ «${escapeHTML(matchedToken?.raw || "متن آیه")}» آغاز می‌شود؛ اشتراکِ واژه به‌تنهایی یکی‌بودنِ معنا را ثابت نمی‌کند.</small></li>`;
  }).join("");
  const items = [curated, sourceQuestion, lexical, thematicItems, contextItems, quranic].filter(Boolean).join("");
  return `<section class="detail-panel research-panel"><p class="eyebrow">کارگاه پرسش‌سازی</p><h3>پژوهش در آیهٔ ${escapeHTML(verse.reference)}</h3><p class="reading-notice">این پرسش‌ها نقطهٔ آغازِ بررسی‌اند، نه پاسخِ قطعی. هر برداشت را به واژه، سیاق و منبعِ روشن پیوند دهید؛ شباهتِ لفظی به‌تنهایی معنای یکسان را ثابت نمی‌کند.</p><ol class="research-question-list">${items || `<li><b>پرسش متن‌محور</b><p>واژه‌های محوریِ همین آیه را در متن عربی، ترجمه، آیات مجاور و شرح‌های منبع‌دار ردیابی کنید؛ هر نتیجه را به شاهد مشخص پیوند دهید.</p></li>`}</ol></section>`;
}

function detailPanelTafsir(verse) {
  const entries = tafsirEntries(verse);
  const catalogue = tafsirCatalogCards();
  const major = tenMajorTafsirLinks(verse);
  const extended = state.tafsirRegistry.filter((source) => source.preload === false).map((source) => {
    const loaded = state.tafsirSources.some((item) => item.id === source.id);
    const loading = state.tafsirLoading === source.id;
    const sourceUrl = /^https?:\/\//i.test(String(source.sourceUrl || "")) ? source.sourceUrl : "";
    const action = loaded ? `<span class="tafsir-loaded">متن بارگیری‌شده</span>`
      : source.localAvailable === false ? `<span class="study-unavailable">متن کاملِ این اثر در دسترس نیست</span>${sourceUrl ? `<a class="catalog-source-link" href="${escapeHTML(sourceUrl)}" target="_blank" rel="noopener noreferrer">مشاهدهٔ منبع ↗</a>` : ""}`
      : `<button type="button" data-load-tafsir="${escapeHTML(source.id)}" ${state.tafsirLoading ? "disabled" : ""}>${loading ? "در حال آماده‌سازی…" : "نمایش متن کامل"}</button>`;
    return `<article class="tafsir-choice"><div><b>${escapeHTML(source.title)}</b><small>${escapeHTML(source.author)} · نسخه ${escapeHTML(source.version)}</small></div>${action}</article>`;
  }).join("");
  const loadingNotice = state.tafsirLoading ? `<p class="source-availability" role="status">در حال آماده‌کردنِ متنِ انتخاب‌شده…</p>` : "";
  const errorNotice = state.tafsirLoadFailed ? `<p class="study-unavailable">بارگیری کامل نشد؛ اتصال را بررسی و دوباره روی «نمایش متن کامل» بزنید.</p>` : "";
  // دو منبعِ کوتاهِ پیش‌فرض برای همهٔ آیه‌ها یکسان بارگیری می‌شوند؛ به‌جای تکرارِ پرحجم،
  // فقط در یک بخشِ بسته و با برچسبِ روشن نمایش داده می‌شوند.
  const shorts = entries.filter((entry) => entry.source.preload !== false);
  const shortBody = shorts.map(({ source, text, footnotes }) => `<article class="source-card" lang="${escapeHTML(source.language)}" dir="rtl"><div class="source-card-head"><div><h4>${escapeHTML(source.title)}</h4><p>${escapeHTML(source.author)}</p></div><a href="${escapeHTML(source.sourceUrl)}" target="_blank" rel="noreferrer">نسخه و منبع ↗</a></div><p class="source-citation">${escapeHTML(tafsirCitation(source))}${source.license ? ` · ${escapeHTML(source.license)}` : ""}</p><div class="source-text">${escapeHTML(text)}</div>${footnotes ? `<div class="source-footnotes"><b>پانویسِ منبع</b>${escapeHTML(footnotes)}</div>` : ""}</article>`).join("");
  const shortBlock = shortBody ? `<details class="tafsir-shorts"><summary>گزیده‌های تفسیریِ کوتاه</summary><p class="reading-notice">این نقل‌ها دیدگاهِ همان منبع‌اند؛ آن‌ها را با نامِ اثر و انتسابِ دقیق بخوانید.</p>${shortBody}</details>` : "";
  const curated = detailPanelDossier(verse, "classical");
  return `${curated}<section class="detail-panel tafsir-panel"><p class="eyebrow">منابع تفسیریِ آیه</p><h3>پیوندهای مطالعه و وضعیتِ دسترسی</h3><p class="reading-notice">این بسته فقط کاتالوگ و پیوندِ مطالعه به منابعِ بیرونی را نگه می‌دارد؛ متن یا گزیدهٔ هیچ تفسیر در برنامه گنجانده نمی‌شود، مستقل از وضعیتِ مجوز. این تصمیمِ محصول است و برای افزودنِ متنِ تفسیر مجوزگیری برنامه‌ریزی نشده است. دیدگاه‌ها را در منبع اصلی و با انتسابِ خودش بخوانید.</p>${loadingNotice}${errorNotice}<div class="tafsir-choices"><h4>تفاسیر تکمیلی و پیوندهای مطالعه</h4>${extended}</div>${major}${catalogue}${shortBlock}</section>`;
}

const DOSSIER_FIELDS = {
  notes: { label: "نکته", title: "نکات مهم آیه", eyebrow: "نکات آیه · خوانشِ تحریری" },
  context: { label: "قرینهٔ سیاقی", title: "سیاق و جایگاه", eyebrow: "سیاق · درونِ سوره و مصحف" },
  classical: { label: "خوانش کهن", title: "خوانش‌های کهن", eyebrow: "تفسیرِ کهن · گزارش و استدلال" },
  modern: { label: "پژوهش معاصر", title: "مطالعات معاصر", eyebrow: "مطالعات قرآنی و تفسیریِ معاصر" },
  critical: { label: "پرسش انتقادی", title: "خوانش انتقادی", eyebrow: "خوانش انتقادی · سنجشِ پیش‌فرض و مرز" },
  research: { label: "پرسش پژوهشی", title: "پژوهش در آیه", eyebrow: "پرسش‌های پژوهشیِ تازه" },
};

const LEGACY_DOSSIER_ORDER = ["notes", "context", "classical", "modern", "critical", "research"];
const STANDARD3_FIELD_FALLBACKS = [
  { id: "bibleComparison", label: "مقایسه با کتاب مقدس", description: "مقایسهٔ بینامتنی با موضعِ دقیق و نسخهٔ مشخص؛ شباهت و تفاوت را از ادعای وابستگی جدا کنید." },
  { id: "guidanceDiscourse", label: "گفتمان هدایتی قرآن", description: "گوینده، مخاطب، کنشِ گفتاری و کارکردِ هدایتیِ آیه را با شاهدِ خودِ متن بررسی کنید." },
  { id: "shubuhat", label: "شبهات و سنجش استدلال‌ها", description: "اعتراضِ واقعی و مستند، پاسخ‌های موجود و مرزِ استدلال؛ بدونِ ساختنِ شبههٔ پوشالی." },
  { id: "modernSciences", label: "نسبت با علوم جدید", description: "نسبتی محدود و آزمون‌پذیر با پژوهشِ علمی؛ نه تطبیقِ پسینی یا ادعای اعجازِ بی‌شاهد." },
  { id: "qiraat", label: "قرائات", description: "صورتِ قرائت، انتساب و مرجعِ معتبر؛ اگر شاهدِ اختلاف نیست، قرائتِ تازه نسازید." },
  { id: "philosophicalFoundations", label: "مبانی فلسفی", description: "مفروضاتِ فلسفیِ یک خوانش با تفکیکِ دلالتِ آیه از دستگاه‌هایِ مفهومیِ پسین." },
  { id: "linguistics", label: "زبان‌شناسی", description: "تحلیلِ صرفی، نحوی، معناشناختی یا کاربردشناختی با شاهدِ عربی و ارجاعِ مقابله‌شده." },
  { id: "criticalDiscourseAnalysis", label: "تحلیل گفتمان انتقادی", description: "تحلیلِ روش‌مندِ کنشگران، جایگاه‌ها و روابطِ قدرت با تفکیکِ توصیف از داوری." },
  { id: "historicalContext", label: "زمینه تاریخی", description: "گزارش‌های تاریخی و اسبابِ نزول با ذکرِ اختلافِ نقل، وثاقت و مرزِ بازسازی." },
  { id: "balaghaNazm", label: "بلاغت و نظم", description: "ساختِ بلاغی یا پیوندِ نظمیِ مشاهده‌پذیر با شاهدِ عربی و مرزِ استنباط." },
];

function dossierFor(verse) {
  const id = typeof verse === "string" ? verse : verse?.id;
  if (!id) return null;
  const base = (state.verseDossiers && state.verseDossiers[id]) || {};
  const supplementary = (state.standard3Dossier && state.standard3Dossier.verses && state.standard3Dossier.verses[id]) || {};
  if (!Object.keys(base).length && !Object.keys(supplementary).length) return null;
  // رکوردهای سیاستِ v2 بر پایهٔ پنج‌مدخلیِ قدیمی مقدم‌اند؛ محتوای قدیمی حذف نمی‌شود و در
  // بخشِ «بایگانیِ نسخهٔ پیشین» همان پرونده نمایش داده می‌شود.
  const policyV2 = Number(supplementary.sourcePolicyVersion || 0) >= 2;
  const merged = policyV2 ? { ...base, ...supplementary } : { ...supplementary, ...base };
  merged.extendedFields = supplementary.extendedFields || base.extendedFields || {};
  return merged;
}

function archivedBaseSection(verse) {
  const id = typeof verse === "string" ? verse : verse?.id;
  const base = id ? state.verseDossiers?.[id] : null;
  const supplementary = id ? state.standard3Dossier?.verses?.[id] : null;
  if (!base || !supplementary || Number(supplementary.sourcePolicyVersion || 0) < 2) return "";
  const labels = { notes: "نکات", context: "سیاق", classical: "تفسیر کهن", modern: "تفسیر معاصر", critical: "خوانش انتقادی", research: "پژوهش" };
  const groups = LEGACY_DOSSIER_ORDER.map((fieldId) => {
    const entries = Array.isArray(base[fieldId]) ? base[fieldId] : [];
    if (!entries.length) return "";
    return `<div class="archive-field"><h4>${escapeHTML(labels[fieldId] || fieldId)}</h4><ol>${entries.map((item) => `<li><p>${escapeHTML(item.text || "")}</p><small>${escapeHTML(item.cite || "")}</small></li>`).join("")}</ol></div>`;
  }).join("");
  if (!groups) return "";
  return `<details class="archive-base"><summary>یادداشت‌های پیشینِ همین بخش</summary><p class="reading-notice">این یادداشت‌ها برای تکمیلِ پیشینه نگه داشته شده‌اند؛ پیش از استفاده، آن‌ها را با منبع و سیاقِ آیه بسنجید.</p>${groups}</details>`;
}

function dossierSource(sourceId) {
  return (state.tafsirRegistry || []).find((source) => source.id === sourceId) || null;
}

function dossierKindLabel(item) {
  const labels = {
    "source-quote": "گزیدهٔ مستقیم از متنِ منبع",
    "source-coverage-note": "یادداشتِ منابعِ بررسی‌شده؛ نه نقلِ دیدگاه",
    "short-source-excerpt-note": "گزیدهٔ کوتاه؛ بدونِ تعمیم به دیدگاهِ کامل",
    "editorial-inference": "استنباطِ تحریری، نه نقلِ مفسر",
    "editorial-method-application": "کاربردِ محدودِ چارچوبِ معناشناختی",
    "editorial-critique": "قید و پرسشِ انتقادیِ تحریری",
    "editorial-question": "پرسشِ تحریری، نه نتیجه",
    "editorial-application": "پیشنهادِ تحریری، نه حکم",
  };
  return labels[item.kind] || "";
}

function dossierItems(verse, field) {
  const dossier = dossierFor(verse);
  const items = dossier && Array.isArray(dossier[field]) ? dossier[field] : [];
  if (!items.length) return "";
  const meta = DOSSIER_FIELDS[field] || { label: "بند" };
  return `<ol class="dossier-list">${items.map((item, index) => {
    const source = item.sourceId ? dossierSource(item.sourceId) : null;
    const candidateUrl = item.sourceUrl || source?.sourceUrl || "";
    const sourceUrl = /^https?:\/\//i.test(String(candidateUrl)) ? candidateUrl : "";
    const sourceTitle = source?.title || item.sourceTitle || "منبعِ بیرونی";
    const sourceTradition = source?.tradition || item.tradition || "";
    const sourceLabel = source || sourceUrl ? `<small class="dossier-source-meta">${source ? `منبع: ${escapeHTML(sourceTitle)}${sourceTradition ? ` · ${escapeHTML(sourceTradition)}` : ""} · نسخهٔ ${escapeHTML(source.version || "نامشخص")}` : `ارجاع مستقیم: ${escapeHTML(sourceTitle)}${sourceTradition ? ` · ${escapeHTML(sourceTradition)}` : ""}`}${sourceUrl ? ` · <a href="${escapeHTML(sourceUrl)}" target="_blank" rel="noopener noreferrer">مشاهدهٔ منبع ↗</a>` : ""}</small>` : "";
    const kind = dossierKindLabel(item);
    const language = item.language === "ar" ? "ar" : "fa";
    const direction = "rtl";
    const evidence = item.evidence ? `<small class="dossier-evidence">شاهد / قرینه: ${scholarCite(item.evidence)}</small>` : "";
    const limit = item.limit ? `<small class="dossier-limit">حدّ این خوانش: ${scholarCite(item.limit)}</small>` : "";
    const excerpt = item.truncated ? `<small class="dossier-excerpt-note">گزیده‌ای از موضعِ آیه در منبع؛ برای بافتِ کامل به نسخهٔ پیوندشده مراجعه کنید.</small>` : "";
    return `<li class="dossier-item"><b>${escapeHTML(meta.label)} ${faNumber(index + 1)}</b>${kind ? `<small class="dossier-kind">${escapeHTML(kind)}</small>` : ""}<span class="dossier-text" lang="${language}" dir="${direction}">${scholarCite(item.text)}</span><small class="dossier-citation">${scholarCite(item.cite || "")}</small>${sourceLabel}${evidence}${excerpt}${limit}</li>`;
  }).join("")}</ol>`;
}

const CRITICAL_READING_METHOD = "خوانشِ انتقادی با توجه به دیدگاه‌های مطرح‌شده در منابعِ تفسیری و پژوهش‌های علمی دربارهٔ همین آیه پرسش‌هایی پیش می‌کشد تا پیش‌فرض‌های خوانش، دلیل‌های موافق و مخالف و نسبتِ برداشت با خودِ آیه سنجیده شود. این پرسش‌ها سرآغازِ مطالعه‌اند؛ پاسخِ نهایی را با رجوع به منابعِ ارجاع‌شده و پژوهش‌های دیگر پیگیری کنید.";

function detailPanelDossier(verse, field) {
  const meta = DOSSIER_FIELDS[field];
  const items = dossierItems(verse, field);
  if (!items) return "";
  const dossier = dossierFor(verse);
  const badge = dossier && dossier.standard === 2 ? `<span class="standard-badge">نیازمندِ بازبینی تخصصی</span>` : "";
  const method = field === "critical" ? `<p class="reading-notice critical-method">${escapeHTML(CRITICAL_READING_METHOD)}</p>` : "";
  return `<section class="detail-panel dossier-panel"><p class="eyebrow">${escapeHTML(meta.eyebrow)}</p><h3>${escapeHTML((dossier && dossier.title) || meta.title)}${badge}</h3>${method}${items}</section>`;
}

function allLegacyFieldSection(verse, field) {
  const meta = DOSSIER_FIELDS[field];
  const dossier = dossierFor(verse);
  const items = dossierItems(verse, field);
  const list = items || `<p class="field-gap-note">برای ${escapeHTML(verse.reference)} هنوز شاهدِ مستندی در این بخش گردآوری نشده است.</p>`;
  return `<article class="all-dossier-field"><header><h4>${escapeHTML(meta.title)}</h4><span>${items ? "شواهدِ موجود" : "نیازمند پژوهش"}</span></header>${list}</article>`;
}

function lexicalItemsForVerse(verse) {
  const dossier = state.surahDossiers[String(verse.surah)] || null;
  if (!dossier || !Array.isArray(dossier.vocabulary)) return [];
  const items = [];
  for (const item of dossier.vocabulary) {
    for (const w of Array.isArray(item.words) ? item.words : []) {
      if (surahSingleReference(w.reference) === verse.id) items.push(w);
    }
  }
  return items;
}

function verseLexicalBlock(verse) {
  // واژگانِ همین آیه که در بحثِ لغویِ منابع آمده‌اند؛ گزیده، متنِ خودِ منبع است و
  // معنای تک‌واژه‌ایِ ساخته‌شده ارائه نمی‌شود.
  const dossier = state.surahDossiers[String(verse.surah)] || null;
  if (!dossier || !Array.isArray(dossier.vocabulary)) return "";
  const items = [];
  for (const item of dossier.vocabulary) {
    for (const w of Array.isArray(item.words) ? item.words : []) {
      if (surahSingleReference(w.reference) !== verse.id) continue;
      items.push(`<details class="surah-vocabulary-entry verse-lexical-entry"><summary><b lang="ar" dir="rtl">${escapeHTML(w.surface || w.word || "")}</b><span>${escapeHTML(w.word || "")} · بسامدِ صورت در کل قرآن: ${faNumber(w.frequency || 0)} بار</span></summary><div class="surah-vocabulary-context">${item.focus ? `<p><b>محورِ بحثِ منبع:</b> ${escapeHTML(item.focus)}</p>` : ""}${item.excerpt ? `<blockquote lang="ar" dir="rtl">${escapeHTML(item.excerpt)}</blockquote>` : ""}<small>گزیدهٔ بالا متنِ بحثِ لغویِ ${escapeHTML(surahSourceTitle(item.sourceId))} است؛ شرحِ واژه از همان منبع نقل شده، نه از فرهنگِ بیرونی.</small></div></details>`);
    }
  }
  if (!items.length) return "";
  return `<div class="verse-lexical-block"><p class="eyebrow">واژگانِ دشوارِ همین آیه</p>${items.join("")}</div>`;
}

function standard3FieldSection(verse, definition, compact = false) {
  const dossier = dossierFor(verse);
  const record = dossier?.extendedFields?.[definition.id] || null;
  const entries = Array.isArray(record?.entries) ? record.entries : [];
  const required = Number(state.standard3Dossier?.criteria?.requiredEntriesPerField || 5);
  const minWords = Number(state.standard3Dossier?.criteria?.minimumWordsPerEntry || 14);
  const complete = entries.length >= required && entries.every((entry) => {
    const words = String(entry.text || "").trim().split(/\s+/).filter(Boolean).length;
    return words >= minWords && String(entry.cite || "").trim() && String(entry.evidence || "").trim() && String(entry.limit || "").trim();
  });
  const statusLabel = entries.length ? `${faNumber(entries.length)} مدخلِ ثبت‌شده` : "نیازمند پژوهش";
  const statusClass = complete ? "complete" : entries.length ? "partial" : "pending";
  const entryMarkup = entries.map((entry, index) => {
    const source = entry.sourceId ? dossierSource(entry.sourceId) : null;
    const sourceText = source ? `${source.title}${source.author ? ` · ${source.author}` : ""} · نسخهٔ ${source.version || "نامشخص"}` : (entry.sourceTitle || "");
    const kindLabels = { "editorial-inference": "استنباطِ تحریری، نه نقلِ مفسر", "editorial-critique": "پرسش یا قیدِ انتقادیِ تحریری", "editorial-question": "پرسشِ تحریری، نه نتیجه", "source-attributed-analysis": "تحلیلِ منسوب به منبع", "source-attributed-summary": "گزارشِ منسوب به منبع" };
    const kind = kindLabels[entry.kind] || "";
    return `<li class="standard3-entry"><b>${faNumber(index + 1)}.</b>${kind ? `<small class="standard3-kind">${escapeHTML(kind)}</small>` : ""}<span>${scholarCite(entry.text || "")}</span>${entry.cite ? `<small><b>ارجاع:</b> ${scholarCite(entry.cite)}</small>` : ""}${sourceText ? `<small><b>منبع:</b> ${escapeHTML(sourceText)}</small>` : ""}${entry.evidence ? `<small><b>شاهد:</b> ${scholarCite(entry.evidence)}</small>` : ""}${entry.limit ? `<small><b>حدّ خوانش:</b> ${scholarCite(entry.limit)}</small>` : ""}</li>`;
  }).join("");
  const lexical = definition.id === "linguistics" ? verseLexicalBlock(verse) : "";
  if (compact && !entries.length && !lexical) return "";
  if (compact) {
    return `<article class="all-dossier-field standard3-field"><header><h4>${escapeHTML(definition.label)}</h4><span class="standard3-status ${statusClass}">${statusLabel}</span></header>${lexical}${entryMarkup ? `<ol class="standard3-entry-list">${entryMarkup}</ol>` : ""}</article>`;
  }
  return `<article class="all-dossier-field standard3-field"><header><h4>${escapeHTML(definition.label)}</h4><span class="standard3-status ${statusClass}">${statusLabel}</span></header><p class="standard3-description">${escapeHTML(definition.description || "")}</p>${lexical}${entryMarkup ? `<ol class="standard3-entry-list">${entryMarkup}</ol>` : `<p class="field-gap-note">برای این آیه هنوز شاهدِ پژوهشیِ مستند در این بخش گردآوری نشده است.</p>`}</article>`;
}

const SOURCE_ROLE_LABELS = {
  classical: "تفسیرِ کهن",
  "shia-classical": "تفسیرِ کهنِ شیعی",
  modern: "تفسیرِ معاصر",
  "shia-modern": "تفسیرِ معاصرِ شیعی",
  academic: "پژوهشِ دانشگاهی",
  journal: "مقالهٔ داوری‌شده",
  primary: "متن و ترجمه",
  other: "منبعِ دیگر",
};

function sourceMixBlock(verse) {
  const dossier = dossierFor(verse);
  const mix = Array.isArray(dossier?.sourceMix) ? dossier.sourceMix : [];
  if (!mix.length) return "";
  const rows = mix.map((item) => {
    const role = SOURCE_ROLE_LABELS[item.role] || SOURCE_ROLE_LABELS.other;
    return `<li class="dossier-item"><b>${escapeHTML(item.work)}</b><span>${escapeHTML(role)}</span><small>${Number(item.entries) || 0} مدخل</small></li>`;
  }).join("");
  const coverage = dossier?.coverageNote ? `<p class="reading-notice">${escapeHTML(dossier.coverageNote)}</p>` : "";
  return `<section class="detail-panel source-mix-panel"><p class="eyebrow">شفافیتِ منابع</p><h3>منابعِ همین آیه</h3><p class="reading-notice">فهرستِ زیر منابعی را نشان می‌دهد که در مطالعهٔ این آیه به‌کار رفته‌اند؛ برای جزئیاتِ هر نقل، ارجاعِ همان بند را ببینید.</p><ol class="dossier-list source-mix-list">${rows}</ol>${coverage}</section>`;
}

const LEGACY_STUDY_FIELDS = [
  ["notes", "نکات مهم آیه"],
  ["messages", "پیام‌های آیه"],
  ["principles", "اصول زندگی و مبانی"],
  ["framework", "چارچوب معنایی"],
  ["thematic", "تفسیر موضوعی"],
  ["network", "هم‌نشینیِ واژگانی"],
  ["context", "سیاق و جایگاه"],
  ["research", "پژوهش در آیه"],
];

function legacyStudyGroups(verse) {
  const annotation = reviewedStudyFor(verse);
  if (!annotation) return "";
  const groups = LEGACY_STUDY_FIELDS.map(([fieldId, label]) => {
    const body = reviewedStudyField(verse, fieldId);
    if (!body) return "";
    return `<section class="all-dossier-group legacy-study-group" data-legacy-study="${fieldId}"><h3>${escapeHTML(label)}</h3>${body}</section>`;
  }).join("");
  if (!groups) return "";
  return `<section class="detail-panel legacy-study-panel" data-legacy-study-panel="true"><p class="eyebrow">یادداشت‌های پیشینِ همین آیه</p><h3>برداشت‌های تکمیلی</h3><p class="reading-notice">این یادداشت‌ها برای پیگیریِ بیشتر نگه داشته شده‌اند؛ هر مورد را با شاهد و منبعِ خود بسنجید.</p></section>${groups}`;
}

function fieldIndexItem(tab, label, count) {
  const has = Number(count) > 0;
  return `<button class="field-index-item ${has ? "has-content" : "pending"}" type="button" data-goto-tab="${tab}"><span class="field-index-label">${escapeHTML(label)}</span><span class="field-index-status">${has ? `${faNumber(count)} بند` : "نیازمند پژوهش"}</span><i aria-hidden="true">←</i></button>`;
}

function completeDossierPanel(verse) {
  // چیدمانِ درخواستی: متن و ترجمهٔ آیه در بالای صفحه است؛ این‌جا فقط عنوانِ
  // فیلدها یکجا می‌آید و کاربر با زدن روی هر عنوان وارد محتوای همان فیلد می‌شود.
  const dossier = dossierFor(verse);
  const review = dossier?.reviewStatus || dossier?.status || "وضعیتِ داوری برای این آیه ثبت نشده است.";
  const definitions = standard3FieldDefinitions();
  const baseItems = [
    ["notes", "نکات مهم آیه", (dossier?.notes || []).length],
    ["context", "سیاق و جایگاه", (dossier?.context || []).length],
    ["tafsir", "خوانش‌های کهن و منابع تفسیری", (dossier?.classical || []).length],
    ["modern", "مطالعات معاصر", (dossier?.modern || []).length],
    ["critical", "خوانش انتقادی", (dossier?.critical || []).length],
    ["research", "پژوهش در آیه", (dossier?.research || []).length],
  ].map(([tab, label, count]) => fieldIndexItem(tab, label, count)).join("");
  const annotation = reviewedStudyFor(verse);
  const studyItems = [
    ["messages", "پیام‌های آیه"], ["foundations", "اصول زندگی و مبانی"], ["framework", "چارچوب معنایی"],
    ["thematic", "تفسیر موضوعی"], ["network", "هم‌نشینیِ واژگانی"],
  ].map(([tab, label]) => {
    const fieldId = tab === "foundations" ? "principles" : tab;
    const value = annotation?.[fieldId];
    const count = Array.isArray(value) ? value.length : value ? 1 : 0;
    return fieldIndexItem(tab, label, count);
  }).join("");
  const extendedItems = definitions.map((definition) => {
    const entries = dossier?.extendedFields?.[definition.id]?.entries || [];
    let count = entries.length;
    if (definition.id === "linguistics") count += lexicalItemsForVerse(verse).length;
    return fieldIndexItem(`standard3_${definition.id}`, definition.label, count);
  }).join("");
  return `<section class="complete-dossier"><section class="detail-panel complete-dossier-intro"><p class="eyebrow">پروندهٔ آیه</p><h3>مطالعهٔ آیهٔ ${escapeHTML(verse.reference)}</h3><p class="reading-notice">متن و ترجمهٔ آیه در بالای همین صفحه است. برای دیدنِ برداشت‌ها و شواهد، عنوانِ هر بخش را انتخاب کنید؛ بخشِ بی‌شاهد «نیازمند پژوهش» می‌ماند و با متنِ تکراری پُر نمی‌شود.</p></section><section class="all-dossier-group"><h3>متن، سیاق و تفسیر</h3><div class="field-index-grid">${baseItems}</div></section><section class="all-dossier-group"><h3>برداشت‌ها و پیوندهای معنایی</h3><div class="field-index-grid">${studyItems}</div></section><section class="all-dossier-group"><h3>پرسش‌های تکمیلی</h3><div class="field-index-grid">${extendedItems}</div></section></section>`;
}

function standard3FieldDefinitions() {
  const definitions = state.standard3Dossier?.fields?.length ? state.standard3Dossier.fields : STANDARD3_FIELD_FALLBACKS;
  return definitions;
}

function standard3FieldPanel(verse, fieldId) {
  const definitions = state.standard3Dossier?.fields?.length ? state.standard3Dossier.fields : STANDARD3_FIELD_FALLBACKS;
  const definition = definitions.find((field) => field.id === fieldId) || STANDARD3_FIELD_FALLBACKS.find((field) => field.id === fieldId);
  if (!definition) return completeDossierPanel(verse);
  return `<section class="detail-panel standard3-field-page"><p class="eyebrow">پرسشِ پژوهشی · ${escapeHTML(verse.reference)}</p><h3>${escapeHTML(definition.label)}</h3>${standard3FieldSection(verse, definition)}</section>`;
}

function dossierAnchors(verse, kind) {
  if (!state.scholarAnchorById) return [];
  const ids = (state.scholarLayer && state.scholarLayer[verse.id]) || [];
  return ids.map((id) => state.scholarAnchorById.get(id)).filter((anchor) => anchor && anchor.kind === kind);
}

function detailPanelModern(verse) {
  const curated = detailPanelDossier(verse, "modern");
  if (curated) return curated;
  const pilot = state.scholarPilotData?.[verse.id];
  if (pilot?.modern) {
    const sources = (pilot.anchors || []).map((id) => state.scholarAnchorById?.get(id)).filter(Boolean);
    const citations = sources.map((anchor) => escapeHTML(anchor.cite)).join("؛ ");
    return `<section class="detail-panel dossier-panel"><p class="eyebrow">مطالعات معاصر · نمونهٔ تحریری</p><h3>خوانشِ اختصاصیِ آیهٔ ${escapeHTML(verse.reference)}</h3><p>${scholarCite(pilot.modern)}</p>${citations ? `<small>${citations}</small>` : ""}<p class="scholar-note">این یادداشت به همین آیه اختصاص دارد و به آیاتِ دیگر تعمیم داده نمی‌شود.</p></section>`;
  }
  return `<section class="detail-panel dossier-panel"><p class="eyebrow">مطالعات معاصر</p><h3>پژوهش دربارهٔ همین آیه</h3><p class="reading-notice draft-study-notice">خوانشِ معاصرِ اختصاصی نوشته نشده است. به‌جای آوردنِ پژوهشی هم‌موضوع، منبع‌های مربوط به همین آیه را در بخشِ «منابع تفسیری» ببینید.</p>${dossierCoverage()}</section>`;
}

function detailPanelCritical(verse) {
  const curated = detailPanelDossier(verse, "critical");
  if (curated) return curated;
  const pilot = state.scholarPilotData?.[verse.id];
  if (pilot?.critique) {
    const sources = (pilot.anchors || []).map((id) => state.scholarAnchorById?.get(id)).filter(Boolean);
    const citations = sources.map((anchor) => escapeHTML(anchor.cite)).join("؛ ");
    return `<section class="detail-panel dossier-panel"><p class="eyebrow">خوانش انتقادی · نمونهٔ تحریری</p><h3>حدودِ برداشت از آیهٔ ${escapeHTML(verse.reference)}</h3><p>${scholarCite(pilot.critique)}</p>${citations ? `<small>${citations}</small>` : ""}<p class="scholar-note">این یادداشت به همین آیه اختصاص دارد و به آیاتِ دیگر تعمیم داده نمی‌شود.</p></section>`;
  }
  return `<section class="detail-panel dossier-panel"><p class="eyebrow">خوانش انتقادی</p><h3>سنجشِ برداشت‌ها در آیهٔ ${escapeHTML(verse.reference)}</h3><p class="reading-notice draft-study-notice">برای این آیه هنوز خوانشِ انتقادیِ اختصاصی نوشته نشده است؛ هیچ لنگرِ عمومی یا قیاسِ بیرونی را به‌جای بررسیِ خودِ آیه نمی‌آوریم.</p><p class="reading-notice critical-method">${escapeHTML(CRITICAL_READING_METHOD)}</p>${dossierCoverage()}</section>`;
}

function detailPanelNotes(verse) {
  const curated = detailPanelDossier(verse, "notes");
  if (curated) return curated;
  return `<section class="detail-panel"><p class="eyebrow">نکته‌های آیه</p><h3>متن، نکته‌های قابل پیگیری و شاهدِ منبع‌دار</h3>
    <p class="reading-notice">یک واژه یا عبارت به‌تنهایی معنای نهایی را تعیین نمی‌کند. نخست متن و نقلِ آیه را بخوانید؛ سپس شاهدهای دیگر و مرزِ برداشت را بسنجید.</p>
    ${inlineStudyBody(verse, "notes")}
</section>`;
}

function detailPanelFoundations(verse) {
  return `<section class="detail-panel"><p class="eyebrow">اصول و مبانیِ خواندن آیه</p><h3>اصلِ زندگی و مبنای اندیشه را با شاهد بخوانید.</h3>
    ${sourceEvidenceNotice(verse)}
    ${inlineStudyBody(verse, "principles")}
    ${inlineStudyBody(verse, "foundations")}
</section>`;
}

function semanticModelCards(verse) {
  const anchors = quranicAnchorTerms(verse, 6).map(anchorDistribution);
  const tokens = verseTokens(verse);
  const cues = verseStructureObservations(verse);
  const frameCue = cues.find((item) => item.title.includes("گفتار") || item.title.includes("پرسش") || item.title.includes("مخاطب"));
  const schemaLexicon = [
    { title: "مسیر/حرکت", terms: ["صراط", "سبيل", "سبیل", "هدى", "هدی", "جاء", "ذهب", "رجع"] },
    { title: "ظرف/درون", terms: ["في", "قلب", "صدر", "قلوب", "صدور"] },
    { title: "نور/تاریکی", terms: ["نور", "ظلمات", "ظلمة"] },
    { title: "سنجش/تراز", terms: ["ميزان", "میزان", "وزن", "قسط"] },
    { title: "بالا/پایین", terms: ["فوق", "تحت", "رفع", "نزل", "سماء", "ارض"] },
    { title: "دادوستد", terms: ["اشترى", "اشتری", "باع", "تجارة", "تجاره", "ربح", "خسر"] },
  ].map((schema) => ({ ...schema, hits: tokens.filter((token) => schema.terms.some((term) => normalize(term) === token.key || token.key.includes(normalize(term)) )).map((token) => token.raw) })).filter((schema) => schema.hits.length);
  const izutsu = anchors.length ? `<ul>${anchors.map((item) => `<li><b>واژهٔ کلیدی:</b> «${escapeHTML(item.token)}»؛ در ${faNumber(item.count)} آیه دیده شده است. <b>هم‌نشین‌های این موضع:</b> ${escapeHTML(anchors.filter((other) => other.token !== item.token).map((other) => other.token).join("، ") || "واژهٔ کلیدیِ دیگری شناسایی نشد")}</li>`).join("")}</ul><p><b>خوانشِ واژگانی:</b> هم‌نشینی، تقابل و پراکندگیِ واژه‌ها را بسنجید؛ شمارش به‌تنهایی معنای نهایی نمی‌سازد.</p>` : `<p>در این آیه سرنخِ واژگانیِ کافی برای این پرسش نیافتیم؛ معنا را با سیاق و شواهدِ تفسیری بسنجید.</p>`;
  const fillmore = `<ul><li><b>قابِ زبانی:</b> ${escapeHTML(frameCue?.title || "گزارش یا توصیفِ جمله")}</li><li><b>شاهد:</b> ${escapeHTML(frameCue?.evidence || "عبارتِ آیه را با نحو و سیاق بررسی کنید")}</li><li><b>پرسشِ نقش‌ها:</b> فاعل، کنش، مخاطب و موضوعِ گفتار را از نحو و سیاق تعیین کنید؛ نقشِ حذف‌شده را بدونِ قرینه حدس نزنید.</li></ul><p><b>خوانشِ صحنه:</b> ببینید متن چه کنش و رابطه‌ای را آشکار می‌کند.</p>`;
  const cognitive = schemaLexicon.length ? `<ul>${schemaLexicon.map((item) => `<li><b>${escapeHTML(item.title)}:</b> واژه‌هایِ این آیه: ${escapeHTML([...new Set(item.hits)].join("، "))}.</li>`).join("")}</ul><p>این واژه‌ها پرسشی دربارهٔ تصویر یا تجربهٔ بدنی پیش می‌کشند؛ استعاره یا معنای نهایی را به‌تنهایی ثابت نمی‌کنند.</p>` : `<p>برای این آیه سرنخِ روشنی از تصویرهای این حوزه نیافتیم؛ برداشتِ بی‌شاهد نسازید.</p>`;
  return `<div class="semantic-model-grid"><section class="semantic-model-card"><h4>ایزوتسو: پیوندِ واژه‌ها و جهان‌بینی</h4><p><b>پرسش:</b> واژه‌های کانونیِ این آیه با چه مفاهیم و تقابل‌هایی همراه‌اند؟</p>${izutsu}<p><b>برای ادامه:</b> هم‌نشینی و بسامد را سرنخ بدانید و کاربردهای دیگر و شواهدِ تفسیری را هم بسنجید.</p></section><section class="semantic-model-card"><h4>فیلمور: قاب و نقش‌های صحنه</h4><p><b>پرسش:</b> چه رخدادی یا گفتاری مطرح است و چه کسی چه می‌کند؟</p>${fillmore}<p><b>برای ادامه:</b> نقشِ دستوری و معنایی را از هم متمایز کنید.</p></section><section class="semantic-model-card"><h4>معناشناسی شناختی: تصویر و تجربه</h4><p><b>پرسش:</b> آیا تصویر یا تجربهٔ مکانی و بدنی به فهمِ مفهوم کمک می‌کند؟</p>${cognitive}<p><b>برای ادامه:</b> نبودِ یک واژه، آن تصویر را رد نمی‌کند؛ وجودِ واژه هم نگاشتِ استعاری را به‌تنهایی ثابت نمی‌کند.</p></section></div>`;
}

function detailPanelFramework(verse) {
  const curated = reviewedStudyField(verse, "framework");
  if (curated) return `<section class="detail-panel"><p class="eyebrow">چارچوب معنایی</p><h3>سه رویکرد برای خواندنِ همین آیه</h3>${curated}</section>`;
  return `<section class="detail-panel"><p class="eyebrow">چارچوب معنایی</p><h3>سه پرسش برای خواندنِ همین آیه</h3><p class="reading-notice draft-study-notice">این پیشنهادها سرآغازِ مطالعه‌اند، نه خوانشِ نهایی. هر شاهد را با سیاق و منبعِ تفسیری بسنجید.</p>${semanticModelCards(verse)}</section>`;
}

function detailPanelMessages(verse) {
  const prompts = [...promptsForVerse(), ...closeReadingPrompts(verse)].filter((item, index, items) => items.indexOf(item) === index);
  return `<section class="detail-panel"><p class="eyebrow">پیام‌های آیه</p><h3>پیامِ متن‌محور را با سیاق و منبع بسنجید.</h3>
    ${sourceEvidenceNotice(verse)}
    ${inlineStudyBody(verse, "messages")}
    <p class="reading-notice">پرسش‌های زیر برای تکمیلِ خوانش‌اند، نه جایگزینِ پیام‌های مستندِ بالا. هر پاسخ تفسیری باید به متن، سیاق و منبعِ دقیق تکیه کند.</p>
    <ul class="study-list">${prompts.map((prompt, index) => `<li><b>پرسش ${faNumber(index + 1)}</b>${escapeHTML(prompt)}</li>`).join("")}<li><b>ثبت نتیجهٔ موقت</b>اگر پاسخی یافتید، دلیلِ لفظی، آیه‌های مقایسه‌ای و مأخذ تفسیری را در «یادداشت من» همراه با جلد و صفحه ثبت کنید.</li></ul></section>`;
}

function thematicRelatedVerses(verse) {
  const keys = new Set(verse.evidence.map((item) => `${item.scope || ""}:${item.value || item.label}`));
  return state.matches.filter((item) => item.id !== verse.id && item.evidence.some((evidence) => keys.has(`${evidence.scope || ""}:${evidence.value || evidence.label}`)))
    .sort((a, b) => a.surah - b.surah || a.ayah - b.ayah).slice(0, 8);
}

function detailPanelThematic(verse) {
  const curated = reviewedStudyField(verse, "thematic");
  if (curated) return `<section class="detail-panel thematic-panel"><p class="eyebrow">تفسیر موضوعی</p><h3>پیوندهای موضوعیِ تحریریِ این آیه</h3>${curated}</section>`;
  const relatedVerses = thematicRelatedVerses(verse);
  const citations = [verse, ...relatedVerses.slice(0, 3)].map((item) => {
    const entry = primaryTafsirEntry(item);
    return entry ? `<article class="thematic-source"><h4>${escapeHTML(item.reference)} · ${escapeHTML(entry.source.title)}</h4><blockquote>${escapeHTML(compactSourceText(entry.text, 360))}</blockquote><small>${escapeHTML(tafsirCitation(entry.source))}</small></article>` : "";
  }).filter(Boolean);
  return `<section class="detail-panel thematic-panel"><p class="eyebrow">تفسیر موضوعی · مقایسهٔ شواهد</p><h3>آیاتِ هم‌شاهد و شرح‌های منبع‌دار</h3><p class="reading-notice">در این‌جا آیاتِ دارای واژه یا شاهدِ مشترک و شرح‌های تفسیریِ منبع‌دار کنار هم آمده‌اند. اشتراکِ واژه به‌تنهایی وحدتِ معنا را ثابت نمی‌کند؛ سیاق و دیدگاه‌های تفسیری را نیز بسنجید.</p><p><b>شاهدِ این آیه:</b> ${escapeHTML(verse.evidence.map((item) => item.label).join("، "))}</p>${relatedVerses.length ? `<h4>آیات دیگر با همان شاهد</h4><div class="related-verses">${relatedVerses.map((item) => `<button class="related-verse" type="button" data-related-id="${escapeHTML(item.id)}">${escapeHTML(item.reference)} · ${escapeHTML(item.evidence.filter((e) => verse.evidence.some((v) => v.value === e.value && v.scope === e.scope)).map((e) => e.label).join("، "))}</button>`).join("")}</div>` : `<p>در نتایجِ فعلی آیهٔ دیگری با شاهدِ مشترک نیست؛ این به معنای نبودِ پیوندِ موضوعی در قرآن نیست.</p>`}${citations.length ? `<h4>خوانشِ تفسیریِ قابل مقایسه</h4><div class="thematic-source-list">${citations.join("")}</div>` : `<p class="study-unavailable">شرحِ تفسیریِ این مواضع در دسترس نیست.</p>`}</section>`;
}

function detailPanelNetwork(verse) {
  const curated = reviewedStudyField(verse, "network");
  if (curated) return `<section class="detail-panel network-panel"><p class="eyebrow">هم‌نشینیِ واژگانی</p><h3>واژه‌ها و پیوندهایِ ثبت‌شده برای این آیه</h3>${curated}</section>`;
  const connected = thematicRelatedVerses(verse);
  const local = getContext(verse).filter((item) => item.id !== verse.id);
  const sameSurah = connected.filter((item) => item.surah === verse.surah);
  const otherSurahs = connected.filter((item) => item.surah !== verse.surah);
  const links = (items) => items.length ? `<ul>${items.map((item) => `<li><button class="related-verse" type="button" data-related-id="${escapeHTML(item.id)}">${escapeHTML(item.reference)} · ${escapeHTML(item.evidence[0]?.label || "شاهد")}</button></li>`).join("")}</ul>` : `<p>در آیاتِ هم‌شاهدِ این بخش موضعی ثبت نشده است.</p>`;
  return `<section class="detail-panel network-panel"><p class="eyebrow">هم‌نشینیِ واژگانی</p><h3>از واژه و سیاق به آیاتِ دیگر</h3><p class="reading-notice">این بخش واژه‌های جست‌وجو، آیاتِ مجاور و مواضعِ هم‌شاهد را کنار هم می‌آورد. هم‌جواری یا اشتراکِ واژه به‌تنهایی رابطهٔ علّی، بلاغی یا معنای نهایی را ثابت نمی‌کند.</p><div class="network-grid"><section><h4>واژه‌های شاهدِ جست‌وجو</h4><ul>${verse.evidence.map((item) => `<li><b>${escapeHTML(item.label)}</b> · ${escapeHTML(item.source || "متن")}${item.type === "related" ? " · پیوندِ مرتبط، نه معادلِ قطعی" : ""}</li>`).join("")}</ul></section><section><h4>آیاتِ مجاور</h4>${local.length ? `<ul>${local.map((item) => `<li><b>${escapeHTML(item.reference)}</b><span>${escapeHTML(compactSourceText(item.persian, 150))}</span></li>`).join("")}</ul>` : `<p>آیهٔ مجاوری برای مقایسه در دسترس نیست.</p>`}</section><section><h4>هم‌شاهد در همین سوره</h4>${links(sameSurah)}</section><section><h4>هم‌شاهد در سوره‌های دیگر</h4>${links(otherSurahs)}</section></div><p class="study-capacity">برای بررسیِ نظمِ بلاغی و معنای گسترده‌تر، آیاتِ همان سوره و منابعِ تفسیری را مطالعه کنید.</p></section>`;
}

function detailPanelContext(verse) {
  const dossier = detailPanelDossier(verse, "context");
  if (dossier) {
    const window = getContext(verse);
    const strip = window.length ? `<section class="detail-panel context-strip"><p class="eyebrow">همسایگیِ متن</p><h3>آیه در پنجرهٔ پیش و پس</h3><div class="context-grid">${window.map((item) => `<article class="context-verse ${item.id === verse.id ? "current" : ""}"><b>${escapeHTML(item.reference)}${item.id === verse.id ? " · آیهٔ پژوهش" : ""}</b><p class="context-arabic" lang="ar" dir="rtl">${escapeHTML(item.arabic)}</p><p>${escapeHTML(item.persian)}</p></article>`).join("")}</div></section>` : "";
    return dossier + strip;
  }
  const curated = reviewedStudyField(verse, "context");
  if (curated) return `<section class="detail-panel"><p class="eyebrow">سیاق آیات</p><h3>پیش، خود و پسِ آیه در خوانش تحریری</h3>${curated}<div class="context-grid">${getContext(verse).map((item) => `<article class="context-verse ${item.id === verse.id ? "current" : ""}"><b>${escapeHTML(item.reference)}</b><p class="context-arabic" lang="ar" dir="rtl">${escapeHTML(item.arabic)}</p><p>${escapeHTML(item.persian)}</p></article>`).join("")}</div></section>`;
  const context = getContext(verse);
  return `<section class="detail-panel"><p class="eyebrow">آیه در سیاق سوره</p><h3>پیش و پسِ آیه را کنار هم بخوانید.</h3>${sourceEvidenceNotice(verse)}<p>این آیه‌های پیرامون، راهنمایی برای پرهیز از بریده‌خوانی‌اند و جای مطالعهٔ کاملِ سوره را نمی‌گیرند.</p>
    <div class="context-grid">${context.map((item) => `<button class="context-verse ${item.id === verse.id ? "current" : ""}" data-context-id="${escapeHTML(item.id)}" type="button"><b>${escapeHTML(item.reference)}${item.id === verse.id ? " · آیهٔ پژوهش" : ""}</b><p class="context-arabic" lang="ar" dir="rtl">${escapeHTML(item.arabic)}</p><p>${escapeHTML(item.persian)}</p></button>`).join("")}</div></section>`;
}

function detailPanelQuran(verse) {
  const sameSurah = state.matches.filter((item) => item.surah === verse.surah && item.id !== verse.id).slice(0, 5);
  const curated = reviewedStudyField(verse, "quran");
  return `<section class="detail-panel"><p class="eyebrow">آیه در نسبت با کل قرآن</p><h3>پیوندهای قرآنیِ مستند و جایگاه در همین پژوهش</h3>
    ${curated || sourceEvidenceNotice(verse)}
    <h4>هم‌شاهدهای بازیابی‌شده در مسیر فعلی</h4>
    ${sameSurah.length ? `<div class="related-verses">${sameSurah.map((item) => `<button class="related-verse" type="button" data-related-id="${escapeHTML(item.id)}">${escapeHTML(item.reference)} · ${escapeHTML(item.evidence[0]?.label || "شاهد")}</button>`).join("")}</div>` : "<p>در مسیر فعلی، شاهدِ دیگری از همین سوره بازیابی نشده است؛ این به معنای نبودِ پیوند در قرآن نیست.</p>"}</section>`;
}

function detailPanelNotebook(verse) {
  const saved = state.notebook.find((item) => item.id === verse.id);
  return `<section class="detail-panel"><p class="eyebrow">دفتر پژوهش</p><h3>یادداشت و منبع خود را ثبت کنید.</h3><p>برای تفسیر یا منبع بیرونی، نام اثر، مؤلف، جلد و صفحه را دقیق بنویسید.</p>
    <textarea id="verse-note" class="note-area" placeholder="برداشت موقت، پرسش، یا ارجاع منبع…">${escapeHTML(saved?.note || "")}</textarea>
    <div class="note-actions"><button id="save-note" type="button">ذخیرهٔ یادداشت</button><span id="note-status"></span></div></section>`;
}

function fieldNotePanel(verse, field) {
  const labels = { all: "پروندهٔ کامل", notes: "نکات مهم آیه", foundations: "اصول زندگی و مبانی", framework: "چارچوب معنایی", messages: "پیام‌های آیه", context: "سیاق و جایگاه", thematic: "تفسیر موضوعی", network: "هم‌نشینیِ واژگانی", quran: "نسبت با قرآن", tafsir: "منابع تفسیری آیه", modern: "مطالعات معاصر", critical: "خوانش انتقادی", research: "پژوهش در آیه", application: "کاربست امروز", standard3_bibleComparison: "مقایسه با کتاب مقدس", standard3_guidanceDiscourse: "گفتمان هدایتی قرآن", standard3_shubuhat: "شبهات", standard3_modernSciences: "علوم جدید", standard3_qiraat: "قرائات", standard3_philosophicalFoundations: "مبانی فلسفی", standard3_linguistics: "زبان‌شناسی", standard3_criticalDiscourseAnalysis: "تحلیل گفتمان انتقادی", standard3_historicalContext: "زمینهٔ تاریخی", standard3_balaghaNazm: "بلاغت و نظم" };
  const key = `${verse.id}:${field}`;
  const inputId = `field-note-${field}`;
  const proposalKind = field === "research" ? "research" : field === "messages" ? "messages" : field === "foundations" ? "principles" : "notes";
  return `<section class="field-note-panel"><label for="${inputId}"><b>یادداشت من</b><span>یادداشت شخصی برای بخش «${escapeHTML(labels[field] || field)}»</span></label><textarea id="${inputId}" class="note-area" data-field-note="${escapeHTML(field)}" data-verse-id="${escapeHTML(verse.id)}" maxlength="3000" placeholder="پرسش، برداشت شخصی یا ارجاعی که می‌خواهید برای این بخش نگه دارید…">${escapeHTML(state.fieldNotes[key] || "")}</textarea><small class="field-note-status" aria-live="polite">یادداشت فقط روی همین دستگاه برای مطالعهٔ بعدی نگه داشته می‌شود.</small><details class="field-proposal"><summary>پیشنهاد من برای همین بخش</summary><p class="field-proposal-hint">پیشنهاد شما با شاهدِ همین آیه ثبت می‌شود و پس از بازبینی، مبنای به‌روزرسانیِ همین بخش قرار می‌گیرد.</p>${proposalForm(verse, proposalKind)}</details></section>`;
}

const SCHOLAR_SLICES = {
  notes: ["finding", "witness"],
  messages: ["finding", "classical"],
  principles: ["critique", "classical"],
  foundations: ["witness", "modern"],
  framework: ["modern", "critique"],
  context: ["witness", "classical"],
  network: ["modern", "question"],
  quran: ["finding", "modern"],
  tafsir: ["classical", "critique"],
  research: ["question", "critique", "modern"],
  modern: [],
  critical: [],
  application: [],
};

const SCHOLAR_LABEL = {
  finding: "یافته",
  witness: "شاهدِ متنی",
  classical: "خوانش کهن",
  modern: "پژوهش معاصر",
  critique: "خوانش انتقادی و مرزِ استنباط",
  question: "پرسش پژوهشیِ تازه",
};

function scholarCite(text) {
  return escapeHTML(text).replace(/\*([^*]+)\*/g, "<em>$1</em>");
}

function scholarBlock(verse, field) {
  if (!state.scholarAnchorById) return "";
  const pilot = state.scholarPilotData ? state.scholarPilotData[verse.id] : null;
  const ids = (state.scholarLayer && state.scholarLayer[verse.id]) || [];
  const anchors = ids.map((id) => state.scholarAnchorById.get(id)).filter(Boolean);
  if (!pilot && !anchors.length) return "";

  const rows = [];
  if (pilot) {
    for (const key of SCHOLAR_SLICES[field] || ["finding"]) {
      if (pilot[key]) {
        rows.push(`<li><b>${SCHOLAR_LABEL[key]}</b><span>${scholarCite(pilot[key])}</span></li>`);
      }
    }
    if (["context", "tafsir", "notes"].includes(field) && pilot.witness) {
      // شاهدِ متنی در این سه بخش تکرار نمی‌شود اگر پیش‌تر آمده باشد
    }
  } else {
    const wantCritique = ["principles", "research", "framework", "tafsir"].includes(field);
    const wantQuestion = ["research", "network"].includes(field);
    anchors.slice(0, 3).forEach((anchor) => {
      const kind = anchor.kind === "کهن" ? "خوانش کهن" : "پژوهش معاصر";
      rows.push(`<li><b>${kind} · ${escapeHTML(anchor.field)}</b><span>${scholarCite(anchor.claim)}</span><small>${scholarCite(anchor.cite)}</small></li>`);
      if (wantCritique) {
        rows.push(`<li><b>${SCHOLAR_LABEL.critique}</b><span>${scholarCite(anchor.limit)}</span></li>`);
      }
      if (wantQuestion) {
        rows.push(`<li><b>${SCHOLAR_LABEL.question}</b><span>${scholarCite(anchor.question)}</span></li>`);
      }
    });
  }

  const badge = pilot ? "بازبینی‌شده" : "پیش‌نویسِ تحلیلی";
  const note = pilot
    ? "این بخش با خوانشِ اختصاصیِ همین آیه نوشته شده و هر بندش شاهد یا منبع دارد."
    : "این بندها از بانکِ منابعِ کهن و پژوهش‌های داوری‌شده برگرفته شده‌اند و برای همین آیه انتخاب شده‌اند؛ ابزارِ سنجشِ خوانش‌اند، نه تفسیرِ نهایی.";
  return `<section class="scholar-layer"><p class="eyebrow">لایهٔ پژوهشی <span class="scholar-badge ${pilot ? "reviewed" : "draft"}">${badge}</span></p><ul class="scholar-list">${rows.join("")}</ul><p class="scholar-note">${note}</p></section>`;
}

function orderedApplicationIds() {
  return Object.keys(state.scholarApplication || {}).sort((a, b) => {
    const [s1, a1] = a.split(":").map(Number);
    const [s2, a2] = b.split(":").map(Number);
    return s1 - s2 || a1 - a2;
  });
}

function batchForVerse(id) {
  const meta = state.scholarApplicationMeta;
  if (!meta || !meta.batches.length) return null;
  const index = orderedApplicationIds().indexOf(id);
  if (index < 0) return null;
  let edge = 0;
  for (const batch of meta.batches) {
    edge += batch.count || 0;
    if (index < edge) return batch;
  }
  return meta.batches[meta.batches.length - 1];
}

function applicationPanel(verse) {
  if (verse.surah === 1) return "";
  const meta = state.scholarApplicationMeta;
  const entry = state.scholarApplication ? state.scholarApplication[verse.id] : null;
  const head = `<p class="eyebrow">کاربست امروز · استنباط، نه متن</p><h3>از متن به میدان، با مرزِ روشن</h3>
    <p class="reading-notice">هر پیشنهادِ کاربردی باید شاهدِ لفظی، استنباطِ روشن، منبعِ دقیق و مرزِ سوءاستفاده داشته باشد؛ کاربردِ بی‌شاهد، شعار است.</p>`;

  const uses = entry && Array.isArray(entry.uses) ? entry.uses.slice(0, 4) : (entry ? [entry] : []);
  if (uses.length) {
    const cards = uses.map((use, index) => `<article class="apply-card">
        <p class="apply-field"><b>${faNumber(index + 1)}.</b> ${escapeHTML(use.field)}</p>
        ${use.basis ? `<p class="apply-basis">شاهدِ متنی: «${escapeHTML(use.basis)}»</p>` : ""}
        <p class="apply-text">${scholarCite(use.text)}</p>
        <p class="apply-cite">${scholarCite(use.cite || "")}</p>
        <p class="apply-guard"><b>مرزِ سوءاستفاده</b>${scholarCite(use.guard || "")}</p>
      </article>`).join("");
    const pending = uses.length < 4 ? `<p class="apply-pending">برای این آیه ${faNumber(4 - uses.length)} کاربستِ دیگر در بازبینی است.</p>` : "";
    return `<section class="detail-panel application-panel">${head}<div class="apply-grid">${cards}</div>${pending}</section>`;
  }
  return `<section class="detail-panel application-panel">${head}
    <p class="apply-empty">برای این آیه هنوز کاربستِ مستندی فراهم نشده است. پیش از هر تطبیقِ امروزی، شاهدِ لفظی، سیاق و مرزِ استنباط را روشن کنید.</p>
    ${methodBlock(meta)}
  </section>`;
}

function methodBlock(meta) {
  const method = meta && meta.method;
  if (!method) return "";
  return `<div class="apply-method"><p class="eyebrow">${escapeHTML(method.title)}</p><ol>${method.steps.map((step) => `<li>${scholarCite(step)}</li>`).join("")}</ol><p class="apply-rule">${scholarCite(method.rule)}</p><p class="scholar-note">${scholarCite(method.cite)}</p></div>`;
}

function renderDetailPanel() {
  const verse = state.selected;
  if (!verse) return;
  if (state.detailTab === "application") state.detailTab = "all";
  const standard3Definitions = state.standard3Dossier?.fields?.length ? state.standard3Dossier.fields : STANDARD3_FIELD_FALLBACKS;
  const panels = {
    ...Object.fromEntries(standard3Definitions.map((field) => [`standard3_${field.id}`, (item) => standard3FieldPanel(item, field.id)])),
    all: completeDossierPanel,
    notes: detailPanelNotes,
    foundations: detailPanelFoundations,
    framework: detailPanelFramework,
    messages: detailPanelMessages,
    context: detailPanelContext,
    thematic: detailPanelThematic,
    network: detailPanelNetwork,
    quran: detailPanelQuran,
    tafsir: detailPanelTafsir,
    modern: detailPanelModern,
    critical: detailPanelCritical,
    research: detailPanelResearch,
    application: applicationPanel,
  };
  const panel = (panels[state.detailTab] || detailPanelNotes)(verse);
  const researchSubmission = state.detailTab === "research" ? `<section class="detail-panel research-submission"><h3>برداشت یا پیشنهاد پژوهش من</h3><p>موضوع را همراه شاهدی از همین آیه بفرستید؛ پیشنهاد تا بازبینی مدیر منتشر نمی‌شود.</p>${proposalForm(verse, "research")}</section>` : "";
  // لایهٔ پژوهشیِ عمومی فقط برای آیه‌های بدونِ پروندهٔ تحریری نمایش داده می‌شود؛
  // برای آیه‌های دارای پرونده، همان بندهای اختصاصیِ هر فیلد کافی است و تکرار لازم نیست.
  const isStandard3Field = state.detailTab.startsWith("standard3_");
  const scholar = (!dossierFor(verse) && !isStandard3Field && !["all", "modern", "critical"].includes(state.detailTab)) ? scholarBlock(verse, state.detailTab) : "";
  $("#detail-panels").innerHTML = `${panel}${scholar}${fieldNotePanel(verse, state.detailTab)}${researchSubmission}`;
}

function saveNote() {
  const input = $("#verse-note");
  if (!input || !state.selected) return;
  const existing = state.notebook.find((item) => item.id === state.selected.id);
  if (existing) {
    existing.note = input.value.trim().slice(0, 3000);
  } else {
    state.notebook.unshift({
      id: state.selected.id,
      query: state.query,
      reference: state.selected.reference,
      arabic: state.selected.arabic,
      persian: state.selected.persian,
      note: input.value.trim().slice(0, 3000),
      savedAt: new Date().toISOString(),
    });
  }
  persistNotebook();
  updateSaveButton();
  $("#note-status").textContent = "یادداشت ذخیره شد.";
}

function surahRecords(surah) {
  return state.corpus.filter((record) => record.surah === surah);
}

function openLibrary(mode, shouldNavigate = true) {
  state.libraryMode = mode;
  $("#library-index-back").hidden = mode === "index";
  const surahs = [...new Map(state.corpus.map((record) => [record.surah, record])).values()];
  if (mode === "index") {
    $("#library-title").textContent = "کتابخانهٔ پژوهش قرآنی";
    $("#library-description").textContent = "از این‌جا میان پروندهٔ سوره‌ها، نقشهٔ موضوعی، مسیرهای روایی، بانک پرسش‌ها و منابعِ مطالعه جابه‌جا شوید.";
    $("#library-list").innerHTML = `
      <button class="library-card" type="button" data-library-mode="surahs"><b>پروندهٔ ۱۱۴ سوره</b><span>ایستگاه‌های متن، موضوعات، مفردات و پیشنهاد پژوهشی</span><i>←</i></button>
      <button class="library-card" type="button" data-library-mode="topics"><b>نقشهٔ موضوعات قرآنی</b><span>مسیرهای واژگانی برای ورود به آیات</span><i>←</i></button>
      <button class="library-card" type="button" data-library-mode="stories"><b>داستان‌ها و مسیرهای روایی</b><span>بازه‌های آیات و پرسش‌های خوانش</span><i>←</i></button>
      <button class="library-card" type="button" data-open-research-bank><b>بانک موضوعات پژوهشی</b><span>پیشنهادهای پژوهش در فارسی، عربی و انگلیسی</span><i>←</i></button>
      <button class="library-card" type="button" data-library-mode="sources"><b>منابع و مقصدهای مطالعه</b><span>فهرست آثار تفسیری و پیوندهای بیرونی</span><i>←</i></button>`;
  } else if (mode === "sources") {
    const sources = tafsirStudySources();
    $("#library-title").textContent = "منابع و مقصدهای مطالعه";
    $("#library-description").textContent = "فهرستِ تفاسیر منتخب با پیوندِ کتابخانه یا صفحهٔ آیه‌محور؛ مقصدِ مطالعه با نسخهٔ به‌کاررفته در داده‌ها یکی فرض نمی‌شود و پیوند به‌تنهایی مجوزِ بازنشر را ثابت نمی‌کند.";
    $("#library-list").innerHTML = sources.map((source) => {
      const href = sourceStudyHref(source);
      const destination = href ? `<a class="catalog-source-link" href="${escapeHTML(href)}" target="_blank" rel="noopener noreferrer">${escapeHTML(source.studyLinkLabel || "مطالعه در منبع ↗")}</a>` : `<span class="study-unavailable">مقصد مطالعه هنوز تأیید نشده است</span>`;
      const facts = [source.author, source.language, source.tradition, source.version ? `نسخهٔ ${source.version}` : ""].filter(Boolean).join(" · ");
      return `<article class="library-card library-source-card"><div><b>${escapeHTML(source.title || "")}</b><span>${escapeHTML(facts)}</span></div>${destination}</article>`;
    }).join("");
  } else if (mode === "surahs") {
    $("#library-title").textContent = "پژوهش در ۱۱۴ سوره";
    $("#library-description").textContent = "در پروندهٔ هر سوره، ایستگاه‌های متن‌محور، موضوعاتِ دارای شاهد، واژه‌های دشوار و پیوندِ منابع را جداگانه ببینید؛ نقلِ تفسیر در بستهٔ انتشار نمی‌آید.";
    $("#library-list").innerHTML = surahs.map((surah) => `<button class="library-card" type="button" data-surah="${surah.surah}"><b>${faNumber(surah.surah)} · ${escapeHTML(surah.surahName)}</b><span>${escapeHTML(surah.revelation)} · ${faNumber(surahRecords(surah.surah).length)} آیه</span><i>←</i></button>`).join("");
  } else if (mode === "topics") {
    const byId = new Map(state.concepts.map((concept) => [concept.id, concept]));
    $("#library-title").textContent = "نقشهٔ گستردهٔ موضوعات قرآن";
    $("#library-description").textContent = `${faNumber(state.concepts.length)} مسیر واژگانیِ شفاف در پنج حوزه آماده است. هر موضوع با واژه‌های عربیِ قابل مشاهده جست‌وجو می‌شود؛ این فهرست، نقشهٔ ورود به متن است نه فهرستِ تفسیرهای قطعی.`;
    $("#library-list").innerHTML = state.topicCategories.map((category) => {
      const concepts = category.topics.map((id) => byId.get(id)).filter(Boolean);
      return `<section class="topic-category"><p class="eyebrow">${escapeHTML(category.title)}</p><p>${escapeHTML(category.description)}</p><div class="topic-catalog-list">${concepts.map((concept) => `<button type="button" data-topic-concept="${escapeHTML(concept.id)}">${escapeHTML(concept.title)}</button>`).join("")}</div></section>`;
    }).join("");
  } else {
    $("#library-title").textContent = "داستان‌ها و مسیرهای روایی قرآن";
    $("#library-description").textContent = "هر مسیر روایی، بازهٔ آیات و پرسشِ خوانش خود را دارد. فهرست فعلی مسیرهای آغازین است و برای پوشش کامل‌تر، با منابعِ چندگانه نسخه‌بندی می‌شود.";
    $("#library-list").innerHTML = state.stories.map((story) => `<button class="library-card story-card" type="button" data-story="${escapeHTML(story.id)}"><b>${escapeHTML(story.title)}</b><span>${story.passages.map((passage) => `${faNumber(passage.surah)}:${faNumber(passage.start)}–${faNumber(passage.end)}`).join(" · ")}</span><i>←</i></button>`).join("");
  }
  if (shouldNavigate) navigate("library");
  else showScreen("library");
}

function openSurah(surahNumber, shouldNavigate = true) {
  const records = surahRecords(Number(surahNumber));
  if (!records.length) return;
  const sample = records[0];
  state.selectedSurah = { number: sample.surah, name: sample.surahName, revelation: sample.revelation, verses: records.length };
  state.surahTab = "overview";
  renderSurah();
  if (shouldNavigate) navigate("surah", String(surahNumber));
  else showScreen("surah", String(surahNumber));
}

function surahReferenceLabel(reference) {
  const match = String(reference || "").match(/^(\d+):(\d+)(?:-(\d+))?$/);
  if (!match) return String(reference || "");
  const [, surahNumber, start, end] = match;
  const label = `${faNumber(Number(surahNumber))}:${faNumber(Number(start))}`;
  return end ? `${label}–${faNumber(Number(end))}` : label;
}

function surahSingleReference(reference) {
  // بازه‌هایی مانند «2:1-5» به نخستین آیهٔ بازه نگاشت می‌شوند تا دکمه همیشه باز شود.
  const match = String(reference || "").match(/^(\d+):(\d+)/);
  return match ? `${match[1]}:${match[2]}` : String(reference || "");
}

function surahVerseButton(reference, label = "") {
  const single = surahSingleReference(reference);
  const referenceLabel = surahReferenceLabel(reference);
  return `<button class="surah-reference-button" type="button" data-open-surah-verse="${escapeHTML(single)}" aria-label="باز کردن آیهٔ ${escapeHTML(referenceLabel)}"><bdi dir="ltr">${escapeHTML(referenceLabel)}</bdi>${label ? `<span>${escapeHTML(label)}</span>` : ""}</button>`;
}

function surahFieldProposalForm(surah, fieldId, references = []) {
  const anchors = [...new Set((references || []).filter(Boolean).map(surahSingleReference))];
  const anchor = anchors.map((id) => state.recordById.get(id))
    .find((record) => record && record.surah === Number(surah.number))
    || state.recordById.get(`${surah.number}:1`)
    || surahRecords(surah.number)[0];
  return anchor ? proposalForm(anchor, "research", fieldId) : "";
}

function surahSourceTitle(sourceId) {
  const source = state.tafsirSources.find((item) => item.id === sourceId) || (state.tafsirRegistry || []).find((item) => item.id === sourceId);
  return source ? `${source.title}${source.version ? ` · نسخهٔ ${source.version}` : ""}` : "منبعِ ثبت‌شده در پروندهٔ سوره";
}

function tafsirStudySources() {
  const selected = (state.tafsirCatalog || []).find((collection) => collection.id === "ten-major-tafsirs");
  const sources = Array.isArray(selected?.items) && selected.items.length
    ? selected.items
    : (state.tafsirRegistry || []);
  return [...sources].sort((a, b) => String(a.title || "").localeCompare(String(b.title || ""), "fa"));
}

function sourceStudyHref(source, reference = "") {
  if (!source) return "";
  const match = String(reference || "").match(/^(\d+):(\d+)/);
  const verseTemplate = String(source.verseUrlTemplate || "");
  const verseUrl = match ? verseTemplate
    .replaceAll("{surah}", encodeURIComponent(match[1]))
    .replaceAll("{ayah}", encodeURIComponent(match[2])) : "";
  const candidate = /^https:\/\//i.test(verseUrl) ? verseUrl : String(source.studyUrl || source.libraryUrl || "");
  return /^https:\/\//i.test(candidate) ? candidate : "";
}

function surahSourceLink(sourceId, reference = "", label = "مطالعه در منبع ↗") {
  const source = (state.tafsirRegistry || []).find((item) => item.id === sourceId)
    || (state.tafsirSources || []).find((item) => item.id === sourceId);
  const href = sourceStudyHref(source, reference);
  if (!href) return "";
  const linkLabel = source.studyLinkLabel || label;
  return `<a class="catalog-source-link" href="${escapeHTML(href)}" target="_blank" rel="noopener noreferrer">${escapeHTML(linkLabel)}</a>`;
}

function renderTafsirSourceDirectory() {
  const host = $("#tafsir-source-directory");
  if (!host) return;
  const sources = tafsirStudySources();
  host.innerHTML = sources.map((source) => {
    const href = sourceStudyHref(source);
    const destination = href
      ? `<a class="catalog-source-link" href="${escapeHTML(href)}" target="_blank" rel="noopener noreferrer">${escapeHTML(source.studyLinkLabel || "مطالعهٔ منبع ↗")}</a>`
      : `<span class="study-unavailable">مقصد مطالعه هنوز تأیید نشده است</span>`;
    const facts = [source.author, source.language, source.tradition, source.version ? `نسخهٔ ${source.version}` : ""].filter(Boolean).join(" · ");
    return `<article class="source-directory-card"><div><h4>${escapeHTML(source.title || "")}</h4><small>${escapeHTML(facts)}</small></div>${destination}</article>`;
  }).join("");
}

function renderSurahOverview(surah, dossier) {
  const points = (Array.isArray(dossier.overview) ? dossier.overview : []).map((point) => {
    const witnesses = (Array.isArray(point.headings) ? point.headings : []).filter(Boolean);
    const list = witnesses.length ? `<ul class="surah-heading-list">${witnesses.map((word) => `<li lang="ar" dir="rtl">${escapeHTML(word)}</li>`).join("")}</ul>` : "";
    const sourceLink = point.sourceId ? surahSourceLink(point.sourceId, point.reference, "مطالعهٔ منبع تفسیری ↗") : "";
    return `<article class="surah-overview-point"><header><b>${escapeHTML(point.title || "ایستگاهِ خوانش")}</b>${point.reference ? surahVerseButton(point.reference) : ""}</header><small>بازهٔ خوانش در متن قرآن${point.reference ? ` · ${escapeHTML(surahReferenceLabel(point.reference))}` : ""}</small>${list ? `<p class="surah-witness-label">واژه‌های قرآنیِ شاهد در این بازه</p>${list}` : ""}${sourceLink ? `<div class="surah-source-link-row"><span>${escapeHTML(surahSourceTitle(point.sourceId))}</span>${sourceLink}</div>` : ""}</article>`;
  }).join("");
  const fieldForm = surahFieldProposalForm(surah, "overview", (dossier.overview || []).map((point) => point.reference));
  return `<section class="detail-panel surah-overview-panel"><p class="eyebrow">نمای کلی سوره</p><h3>ایستگاه‌های خوانشِ متن و پیوندِ مطالعه</h3><p class="reading-notice">ایستگاه‌ها بازه‌های مشخصِ متن قرآن‌اند؛ واژه‌های شاهد به همان متن برمی‌گردند و به‌جای سرخط یا گزیدهٔ تفسیر نشسته‌اند. پیوندِ هر منبع بیرونی جداگانه برچسب خورده است. این نقشه ادعای اجماع یا تفسیرِ قطعی ندارد.</p><div class="surah-overview-grid">${points || `<p class="study-unavailable">ایستگاهِ خوانش برای این سوره در دسترس نیست.</p>`}</div>${fieldForm}</section>`;
}

function renderSurahThemes(dossier, surah) {
  const themes = (Array.isArray(dossier.themes) ? dossier.themes : [])
    .filter((theme) => theme && ["lexical-witness", "quran-word-index"].includes(theme.kind));
  const cards = themes.map((theme) => {
    const references = [...new Set((Array.isArray(theme.references) ? theme.references : []).filter(Boolean))];
    const witnesses = [...new Set((Array.isArray(theme.witnesses) ? theme.witnesses : []).filter(Boolean))];
    const witnessList = witnesses.length
      ? `<p class="surah-theme-witnesses"><b>واژه‌های قرآنیِ شاهد:</b> <span lang="ar" dir="rtl">${witnesses.map(escapeHTML).join("، ")}</span></p>` : "";
    const count = Number(theme.count) || references.length;
    const refs = references.length ? `<div class="surah-reference-list"><span>مواضعِ نمونه:</span>${references.slice(0, 8).map((reference) => surahVerseButton(reference)).join("")}</div>` : "";
    return `<article class="surah-theme-card"><header><h4>${escapeHTML(theme.title || "واژه‌های برجستهٔ متن")}</h4><span>${faNumber(count)} آیه</span></header>${witnessList}<p class="surah-theme-prompt">پرسشِ خوانش: این واژه در هر موضع چه نقشی دارد و آیاتِ پیش و پس چه قرینه‌ای می‌دهند؟ شمارش یا هم‌نشینی به‌تنهایی تفسیرِ نهایی نیست.</p>${refs}</article>`;
  }).join("");
  const fieldForm = surahFieldProposalForm(surah, "themes", themes.flatMap((theme) => theme.references || []));
  return `<section class="detail-panel surah-themes-panel"><p class="eyebrow">موضوعات و کلیدواژه‌ها</p><h3>موضوع‌های متن‌محور با شاهدهای قرآنی</h3><p class="reading-notice">هر کارت نامِ یک مسیرِ موضوعی و واژه‌های واقعیِ متن را به مواضعِ همین سوره وصل می‌کند. این نمایه نقلِ تفسیر نیست و دربارهٔ معنای نهایی حکم نمی‌دهد؛ برای شرح، منابعِ بیرونی را در بخشِ «خوانش و تأمل» دنبال کنید.</p><div class="surah-theme-grid">${cards || `<p class="study-unavailable">نمایهٔ واژگانی برای این سوره در دسترس نیست.</p>`}</div>${fieldForm}</section>`;
}

function renderSurahVocabulary(surah, dossier) {
  const entries = (Array.isArray(dossier.vocabulary) ? dossier.vocabulary : []).map((item) => {
    const words = (Array.isArray(item.words) ? item.words : []).map((word) => {
      const displayWord = word.word || word.surface || "واژهٔ قرآنی";
      const sourceLink = item.sourceId ? surahSourceLink(item.sourceId, word.reference, "پیوندِ مطالعهٔ مرتبط ↗") : "";
      return `<details class="surah-vocabulary-entry"><summary><b lang="ar" dir="rtl">${escapeHTML(word.surface || displayWord)}</b><span>${escapeHTML(displayWord)} · صورتِ ثبت‌شده در قرآن ${faNumber(word.frequency || 0)} بار · ${escapeHTML(surahReferenceLabel(word.reference || ""))}</span></summary><div class="surah-vocabulary-context"><p class="reading-notice">این مدخل، صورتِ دقیق و موضعِ واژه را برای بررسی نشان می‌دهد؛ تعریف یا گزیدهٔ تفسیری در بستهٔ انتشار بازنشر نشده است.</p>${word.reference ? surahVerseButton(word.reference, "بازکردن پروندهٔ آیه") : ""}${sourceLink}</div></details>`;
    }).join("");
    return words;
  }).filter(Boolean).join("");
  const fieldForm = surahFieldProposalForm(surah, "vocabulary", (dossier.vocabulary || []).flatMap((item) => (item.words || []).map((word) => word.reference || item.reference)));
  return `<section class="detail-panel surah-vocabulary-panel"><p class="eyebrow">مفردات و لغات دشوار</p><h3>واژه‌های قرآنی برای پیگیری در این سوره</h3><p class="reading-notice">هر مدخل به صورتِ ثبت‌شده در متن، ارجاع و بسامدِ کل قرآن وصل است؛ این داده‌ها تعریف لغت نیستند. برای توضیح معنایی، به پیوندِ منبعِ مشخص‌شده بروید یا فرهنگِ معتبر را جداگانه بررسی کنید.</p><div class="surah-vocabulary-list">${entries || `<p class="study-unavailable">واژه‌ای برای نمایش در این فهرست نیست.</p>`}</div><p class="surah-source-note">متنِ عربی با انتسابِ Tanzil Uthmani نمایش داده می‌شود؛ مشخصاتِ متن و ترجمه در بخشِ منابع آمده است.</p>${fieldForm}</section>`;
}

function reflectionDomain(text) {
  const domains = [
    ["عقیده و ایمان", /ایمان|عقید|توحید|شرک|نفاق|کفر|هدایت|ضلال/],
    ["سرنوشت و آخرت", /آخرت|قیامت|حساب|جزا|عذاب|بهشت|جهنم|مرگ|اجل/],
    ["اخلاق و رفتار", /تقوا|صبر|عدل|ظلم|صدق|کذب|رحمت|غضب|حلم|شکر/],
    ["عبادت و رابطه با خدا", /عبادت|صلاة|نماز|دعا|ذکر|توبه|استغفار|قرب/],
    ["زندگی اجتماعی", /ناس|قوم|اهل|مال|یتیم|فقیر|حقوق|امانت/],
  ];
  for (const [label, pattern] of domains) if (pattern.test(text)) return label;
  return "اندیشه و زندگی";
}

function reflectionKeySentence(quote) {
  const sentences = String(quote || "").split(/(?<=[.!؟?؛。])\s+/).map((x) => x.trim()).filter(Boolean);
  if (!sentences.length) return "";
  const scored = sentences.map((sentence) => {
    const words = sentence.split(/\s+/).filter(Boolean).length;
    let score = words >= 6 && words <= 30 ? 2 : 0;
    if (/من |إن |لا |ما |قد |لن |لم |علی|على|یجب|ينبغي|حقیقة|حق/.test(sentence)) score += 1;
    return { sentence, score, words };
  }).sort((a, b) => b.score - a.score || a.words - b.words);
  const best = scored[0].sentence;
  return best.length > 220 ? `${best.slice(0, 220)}…` : best;
}

function renderSurahReflections(surah, dossier) {
  const uniqueLinks = new Map();
  for (const item of Array.isArray(dossier.reflections) ? dossier.reflections : []) {
    if (!item?.sourceId || !item?.reference || !surahSourceLink(item.sourceId, item.reference)) continue;
    uniqueLinks.set(`${item.sourceId}:${item.reference}`, item);
  }
  const cards = [...uniqueLinks.values()].slice(0, 18).map((item) => {
    const sourceLink = surahSourceLink(item.sourceId, item.reference, "بازکردن مقصدِ مطالعه ↗");
    return `<article class="surah-reflection-card"><header><div><h4>پرسشِ خوانش در کنارِ یک منبع</h4><small>${escapeHTML(surahSourceTitle(item.sourceId))} · آیهٔ ${escapeHTML(surahReferenceLabel(item.reference))}</small></div>${surahVerseButton(item.reference)}</header><p class="reflection-domain"><b>پرسش:</b> در این بازه، کدام ادعا از خودِ آیه برمی‌آید و کدام توضیح را باید به منبعِ تفسیری نسبت داد؟</p><p>متنِ تفسیر در برنامه نقل نشده است؛ آیه را در سیاق بخوانید و برای دیدنِ شرح، مقصدِ مطالعه را باز کنید.</p>${sourceLink}</article>`;
  }).join("");
  const fieldForm = surahFieldProposalForm(surah, "reflections", [...uniqueLinks.values()].map((item) => item.reference));
  return `<section class="detail-panel surah-reflections-panel"><p class="eyebrow">خوانش و پرسش‌های تأملی</p><h3>مطالعهٔ منبع‌محور بدون بازنشرِ نقل</h3><p class="reading-notice">به‌جای گزیده‌های فاقدِ بازبینیِ حقوقی، این بخش آیه و مقصدِ مطالعهٔ بیرونی را کنارِ پرسشِ سنجشِ متن می‌گذارد. پیوند، مسیرِ مطالعه است و به معنای تأییدِ دیدگاه یا مجوزِ بازنشر نیست.</p><div class="surah-reflection-list">${cards || `<p class="study-unavailable">پیوندِ منبعی برای این سوره ثبت نشده است.</p>`}</div>${fieldForm}</section>`;
}

function renderSurah() {
  const surah = state.selectedSurah;
  if (!surah) return;
  const dossier = state.surahDossiers[String(surah.number)];
  $("#surah-reference").textContent = `سورهٔ ${faNumber(surah.number)} · ${surah.revelation} · ${faNumber(surah.verses)} آیه`;
  $("#surah-title").textContent = surah.name;
  $("#surah-description").textContent = dossier ? "نمایهٔ متن، موضوعاتِ دارای شاهد، مفردات و مسیرهای مطالعه را در چهار بخشِ پرونده ببینید؛ متنِ تفسیر در این بسته بازنشر نمی‌شود." : "پروندهٔ پژوهشیِ این سوره هنوز آماده نشده است.";
  $$("#surah-screen [data-surah-tab]").forEach((button) => {
    const active = button.dataset.surahTab === state.surahTab;
    button.classList.toggle("active", active);
    button.setAttribute("aria-selected", String(active));
  });
  $("#surah-panels").setAttribute("aria-labelledby", `surah-tab-${state.surahTab}`);
  if (!dossier) {
    $("#surah-panels").innerHTML = `<section class="detail-panel"><p class="study-unavailable">پروندهٔ پژوهشیِ این سوره در دسترس نیست؛ بعداً دوباره تلاش کنید.</p></section>`;
    return;
  }
  const renderers = {
    overview: () => renderSurahOverview(surah, dossier),
    themes: () => renderSurahThemes(dossier, surah),
    vocabulary: () => renderSurahVocabulary(surah, dossier),
    reflections: () => renderSurahReflections(surah, dossier),
  };
  const render = renderers[state.surahTab] || renderers.overview;
  try {
    $("#surah-panels").innerHTML = render();
  } catch (error) {
    // خطای یک بخش نباید کلِ صفحهٔ سوره را از کار بیندازد.
    $("#surah-panels").innerHTML = `<section class="detail-panel"><p class="study-unavailable">نمایشِ این بخشِ پروندهٔ سوره ممکن نشد؛ بخش‌های دیگر از زبانه‌های بالا در دسترس‌اند.</p></section>`;
  }
}

function resultVerse(record, evidence, type = "exact") {
  return { ...record, evidence, type, score: 0 };
}

function prepareSurahVerseResults(surah) {
  state.query = `سورهٔ ${surah.name}`;
  state.concept = null;
  state.terms = [];
  state.matches = surahRecords(surah.number).map((record) => resultVerse(record, [{ label: "آیهٔ این سوره", type: "exact", source: "متنِ قرآن", origin: "پروندهٔ سوره" }]));
  state.shown = PAGE_SIZE;
  state.filter = "all";
  state.contextVerseId = state.matches[0]?.id || null;
  renderResults();
}

function openSurahVerses() {
  if (!state.selectedSurah) return;
  prepareSurahVerseResults(state.selectedSurah);
  navigate("results");
}

function openSurahReference(reference) {
  const record = state.recordById.get(reference);
  if (!record) return;
  const surah = { number: record.surah, name: record.surahName };
  prepareSurahVerseResults(surah);
  openVerse(reference);
}

function storyPassageIds(story) {
  const ids = new Set();
  story.passages.forEach((passage) => {
    for (let ayah = passage.start; ayah <= passage.end; ayah += 1) ids.add(`${passage.surah}:${ayah}`);
  });
  return ids;
}

function storyPassageRecords(story) {
  const records = [];
  const seen = new Set();
  story.passages.forEach((passage) => {
    for (let ayah = passage.start; ayah <= passage.end; ayah += 1) {
      const record = state.recordById.get(`${passage.surah}:${ayah}`);
      if (record && !seen.has(record.id)) {
        seen.add(record.id);
        records.push(record);
      }
    }
  });
  return records;
}

function storyRangeLabel(story) {
  return story.passages.map((passage) => `${faNumber(passage.surah)}:${faNumber(passage.start)}–${faNumber(passage.end)}`).join(" · ");
}

function sourceVerseButton(reference, label = "مشاهدهٔ آیه") {
  const match = String(reference || "").match(/(\d+)\s*:\s*(\d+)/);
  if (!match) return "";
  const record = state.recordById.get(`${Number(match[1])}:${Number(match[2])}`);
  return record ? `<button class="story-reference-button" type="button" data-story-verse-id="${escapeHTML(record.id)}">${escapeHTML(label)} · ${escapeHTML(record.reference)} ←</button>` : "";
}

function renderStory() {
  const story = state.selectedStory;
  if (!story) return;
  const dossier = state.storyDossiers[story.id] || { basis: story.note, charactersDetailed: [], stages: [], keyConcepts: [], topics: [], subtleties: [], lifePrinciples: [], wonders: [], narratology: {}, elements: {}, semiotics: [], applications: [] };
  const records = storyPassageRecords(story);
  const passageCount = records.length;
  const insights = (items, empty = "برای این بخش هنوز دادهٔ آیه‌لنگر ثبت نشده است.") => items?.length ? `<div class="story-insight-list">${items.map((item) => `<article><h4>${escapeHTML(item.title)}</h4><p>${escapeHTML(item.note)}</p>${item.reference ? sourceVerseButton(item.reference, `شاهد ${item.reference}`) : ""}</article>`).join("")}</div>` : `<p>${escapeHTML(empty)}</p>`;
  $("#story-reference").textContent = `${storyRangeLabel(story)} · ${faNumber(passageCount)} آیه`;
  $("#story-title").textContent = story.title;
  $("#story-description").textContent = `${dossier.basis} هر نکته به آیهٔ شاهد پیوند دارد؛ برای تفسیرِ منبع‌دار، پروندهٔ آیه و بخشِ تفاسیر را ببینید.`;
  $$("[data-story-tab]").forEach((button) => button.classList.toggle("active", button.dataset.storyTab === state.storyTab));
  const narratologyItems = [
    ["آغاز روایت", dossier.narratology?.opening], ["گره یا کشمکش", dossier.narratology?.tension], ["چرخش روایت", dossier.narratology?.turn], ["فرجام و افق خوانش", dossier.narratology?.closure],
  ].filter(([, item]) => item).map(([title, item]) => ({ title: `${title}: ${item.title}`, reference: item.reference, note: item.note }));
  const elementItems = [
    dossier.elements?.setting ? { title: "صحنهٔ آغاز", reference: dossier.elements.setting.reference, note: dossier.elements.setting.note } : null,
    dossier.elements?.tension ? { title: "کشمکش", reference: dossier.elements.tension.reference, note: dossier.elements.tension.note } : null,
    dossier.elements?.resolution ? { title: "فرجام", reference: dossier.elements.resolution.reference, note: dossier.elements.resolution.note } : null,
  ].filter(Boolean);
  const panels = {
    verses: `<section class="detail-panel"><p class="eyebrow">همهٔ آیات داستان</p><h3>متن کاملِ بازهٔ روایی</h3><p class="reading-notice">${faNumber(passageCount)} آیهٔ این مسیر در فهرست زیر آمده است. هر آیه را لمس کنید تا پروندهٔ تفصیلی، سیاق و تفاسیر منبع‌دار آن باز شود.</p><div class="story-all-verses">${records.map((record) => `<button class="story-verse-row" type="button" data-story-verse-id="${escapeHTML(record.id)}"><b>${escapeHTML(record.reference)}</b><span lang="ar" dir="rtl">${escapeHTML(record.arabic)}</span><small>${escapeHTML(record.persian)}</small></button>`).join("")}</div></section>`,
    concepts: `<section class="detail-panel"><p class="eyebrow">مفاهیم کلیدی داستان</p><h3>مفهوم‌ها با آیهٔ لنگر</h3><p class="reading-notice">این مفهوم‌ها از صحنه‌ها و گزاره‌های خود روایت استخراج شده‌اند؛ هم‌معناییِ قطعی یا تفسیر نهایی را ادعا نمی‌کنند.</p>${insights(dossier.keyConcepts)}</section>`,
    characters: `<section class="detail-panel"><p class="eyebrow">شخصیت‌ها و نقش‌ها</p><h3>چه کسانی در حرکت روایت نقش دارند؟</h3><div class="story-character-grid">${(dossier.charactersDetailed || []).map((character) => `<article><h4>${escapeHTML(character.name)}</h4><p>${escapeHTML(character.role)}</p>${sourceVerseButton(character.reference, character.reference)}</article>`).join("") || "<p>شخصیت‌ها در حال تکمیل‌اند.</p>"}</div></section>`,
    topics: `<section class="detail-panel"><p class="eyebrow">موضوعات داستان</p><h3>حوزه‌های پژوهشِ قابل پیگیری</h3>${insights(dossier.topics)}</section>`,
    subtleties: `<section class="detail-panel"><p class="eyebrow">نکات و ظرایف داستان</p><h3>به حرکت و ترتیبِ صحنه‌ها دقت کنید.</h3>${insights(dossier.subtleties)}</section>`,
    principles: `<section class="detail-panel"><p class="eyebrow">اصول زندگی در داستان</p><h3>قاعده‌های متن‌محور و پرسشِ کاربرد امروز</h3><p class="reading-notice">اصل‌ها آیه‌لنگر دارند؛ کاربست امروز پرسش پژوهشی است، نه نسخه یا حکمِ آماده.</p>${insights(dossier.lifePrinciples)}<div class="story-application-list"><h4>پرسش‌های کاربست امروز</h4>${(dossier.applications || []).map(([area, question]) => `<article><h4>${escapeHTML(area)}</h4><p>${escapeHTML(question)}</p></article>`).join("")}</div></section>`,
    wonders: `<section class="detail-panel"><p class="eyebrow">شگفتی‌های داستان</p><h3>رخدادهای برجسته در متن</h3><p class="reading-notice">«شگفتی» نام‌گذاریِ یک رخداد برجستهٔ روایت است؛ شرح تفسیری و اعتقادی آن باید در منابع آیه بررسی شود.</p>${insights(dossier.wonders)}</section>`,
    narratology: `<section class="detail-panel"><p class="eyebrow">روایت‌شناسی داستان</p><h3>آغاز، کشمکش، چرخش و فرجام</h3><p>این نقشه به خواننده کمک می‌کند ساختِ روایت را از حافظه یا خلاصه‌گویی جدا کند.</p>${insights(narratologyItems)}</section>`,
    elements: `<section class="detail-panel"><p class="eyebrow">عناصر داستان</p><h3>صحنه، شخصیت، کشمکش و فرجام</h3>${insights(elementItems)}<div class="story-character-grid"><h4>بازیگران و کارکرد روایی</h4>${(dossier.elements?.characters || []).map((character) => `<article><h4>${escapeHTML(character.name)}</h4><p>${escapeHTML(character.role)}</p>${sourceVerseButton(character.reference, character.reference)}</article>`).join("")}</div></section>`,
    semiotics: `<section class="detail-panel"><p class="eyebrow">نشانه‌شناسی داستان</p><h3>نشانه‌های رواییِ قابل مشاهده</h3><p class="reading-notice">این بخش، عنصرِ تکرارشونده یا برجسته در خودِ متن را نشان می‌دهد؛ معنای نهاییِ نشانه را از پیش تعیین نمی‌کند.</p>${insights(dossier.semiotics)}</section>`,
  };
  $("#story-panels").innerHTML = panels[state.storyTab] || panels.verses;
}

function openStory(id, shouldNavigate = true) {
  const story = state.stories.find((item) => item.id === id);
  if (!story) return;
  state.selectedStory = story;
  state.storyTab = "verses";
  renderStory();
  if (shouldNavigate) navigate("story", id);
  else showScreen("story", id);
}

function openStoryPassages() {
  const story = state.selectedStory;
  if (!story) return;
  const ids = storyPassageIds(story);
  state.query = story.title;
  state.concept = null;
  state.terms = [];
  state.matches = [...ids].map((id) => state.recordById.get(id)).filter(Boolean).map((record) => resultVerse(record, [{ label: "آیهٔ مسیر روایی", type: "exact", source: "پروندهٔ داستان", origin: story.note }]));
  state.shown = PAGE_SIZE;
  state.filter = "all";
  state.contextVerseId = state.matches[0]?.id || null;
  renderResults();
  navigate("results");
}

function showScreen(name, verseId = null) {
  state.screen = name;
  $("#search-screen").hidden = name !== "search";
  $("#library-screen").hidden = name !== "library";
  $("#research-bank-screen").hidden = name !== "research-bank";
  $("#network-screen").hidden = name !== "network";
  $("#surah-screen").hidden = name !== "surah";
  $("#story-screen").hidden = name !== "story";
  $("#results-screen").hidden = name !== "results";
  $("#detail-screen").hidden = name !== "detail";
  if (name === "detail" && verseId && state.selected?.id !== verseId) openVerse(verseId, false);
  window.scrollTo({ top: 0, behavior: "auto" });
}

function navigate(name, verseId = null) {
  const hashMap = { search: "", results: "#results", library: `#library/${state.libraryMode || ""}`, "research-bank": "#research-bank", network: `#network/${encodeURIComponent(state.network?.query || "صبر")}`, surah: `#surah/${verseId || state.selectedSurah?.number || ""}`, story: `#story/${verseId || state.selectedStory?.id || ""}` };
  const hash = name === "detail" ? `#verse/${verseId || state.selected?.id || ""}` : hashMap[name];
  history.pushState({ screen: name, verseId }, "", `${location.pathname}${hash}`);
  showScreen(name, verseId);
}

function restoreFromHistory() {
  const hash = location.hash;
  if (hash.startsWith("#network/")) {
    const query = decodeURIComponent(hash.slice(9));
    if (query) {
      openNetwork(query, false);
      return;
    }
  }
  if (hash.startsWith("#library/")) {
    const mode = decodeURIComponent(hash.slice(9));
    if (["index", "surahs", "stories", "topics", "sources"].includes(mode)) {
      openLibrary(mode, false);
      return;
    }
  }
  if (hash === "#research-bank") {
    openResearchBank(false);
    return;
  }
  if (hash.startsWith("#surah/")) {
    const surah = Number(hash.slice(7));
    if (Number.isInteger(surah) && surahRecords(surah).length) {
      openSurah(surah, false);
      return;
    }
  }
  if (hash.startsWith("#story/")) {
    const storyId = decodeURIComponent(hash.slice(7));
    if (state.stories.some((story) => story.id === storyId)) {
      openStory(storyId, false);
      return;
    }
  }
  if (hash.startsWith("#verse/") && state.matches.length) {
    const id = decodeURIComponent(hash.slice(7));
    if (state.matches.some((item) => item.id === id)) {
      openVerse(id, false);
      showScreen("detail");
      return;
    }
  }
  if (hash === "#results" && state.matches.length) {
    showScreen("results");
    return;
  }
  showScreen("search");
}

async function copyDonationCardNumber(event) {
  const button = event.currentTarget;
  const status = $("#donation-status");
  const cardNumber = button.dataset.cardNumber;
  if (!cardNumber) {
    status.textContent = "شمارهٔ کارت در دسترس نیست.";
    return;
  }
  try {
    if (navigator.clipboard?.writeText && window.isSecureContext) {
      await navigator.clipboard.writeText(cardNumber);
    } else {
      const temporary = document.createElement("textarea");
      temporary.value = cardNumber;
      temporary.setAttribute("readonly", "");
      temporary.style.position = "fixed";
      temporary.style.insetInlineStart = "-9999px";
      document.body.appendChild(temporary);
      temporary.select();
      const copied = document.execCommand?.("copy");
      temporary.remove();
      if (!copied) throw new Error("Clipboard unavailable");
    }
    status.textContent = "شمارهٔ کارت کپی شد؛ واریز هر مبلغ کاملاً به انتخاب شماست.";
  } catch {
    status.textContent = "کپی خودکار انجام نشد؛ شماره را لمس طولانی و دستی کپی کنید.";
  }
}

$("#copy-donation-card")?.addEventListener("click", copyDonationCardNumber);

$("#concept-form").addEventListener("submit", (event) => {
  event.preventDefault();
  searchResearchFields();
});

$("#starter-list")?.addEventListener("click", (event) => {
  const button = event.target.closest("[data-concept]");
  if (button) return runStarter(button.dataset.concept);
  if (event.target.closest("[data-open-topic-library]")) openLibrary("topics");
});

$("#open-research-library").addEventListener("click", () => openLibrary("index"));
$("#library-index-back").addEventListener("click", () => openLibrary("index"));
$("#open-research-bank").addEventListener("click", () => openResearchBank());
$("#open-topic-library").addEventListener("click", () => openLibrary("topics"));
$("#open-surah-library").addEventListener("click", () => openLibrary("surahs"));

$("#research-topic-search").addEventListener("input", (event) => {
  state.researchTopicSearch = event.currentTarget.value;
  state.researchTopicShown = RESEARCH_BANK_PAGE_SIZE;
  renderResearchTopicBank();
});
$("#research-topic-category").addEventListener("change", (event) => {
  state.researchTopicCategory = event.currentTarget.value;
  state.researchTopicShown = RESEARCH_BANK_PAGE_SIZE;
  renderResearchTopicBank();
});
$("#research-topic-load-more").addEventListener("click", () => {
  state.researchTopicShown += RESEARCH_BANK_PAGE_SIZE;
  renderResearchTopicBank();
});
$("#research-topic-list").addEventListener("click", (event) => {
  const button = event.target.closest("[data-topic-suggestion]");
  if (button) addBankTopicToProposal(button.dataset.topicSuggestion);
});
$("#research-topic-proposal-form").addEventListener("submit", submitResearchTopicProposals);
$("#local-topic-submissions").addEventListener("click", (event) => {
  const sendButton = event.target.closest("[data-send-local-topic]");
  if (sendButton) return sendLocalTopicSubmission(sendButton.dataset.sendLocalTopic);
  const deleteButton = event.target.closest("[data-delete-local-topic]");
  if (deleteButton) deleteLocalTopicSubmission(deleteButton.dataset.deleteLocalTopic, deleteButton);
});
$("#add-research-topic").addEventListener("click", () => {
  if (!addResearchTopicInput()) $("#research-topic-proposal-status").textContent = "حداکثر ده موضوع در هر نوبت ثبت می‌شود.";
});
$("#research-topic-inputs").addEventListener("click", (event) => {
  const button = event.target.closest("[data-remove-topic-input]");
  if (!button) return;
  button.closest("label")?.remove();
  updateResearchTopicInputLabels();
});
$("#open-network").addEventListener("click", () => openNetwork("صبر"));

$("#network-form").addEventListener("submit", (event) => {
  event.preventDefault();
  openNetwork($("#network-query").value);
});
$("#network-suggestions").addEventListener("click", (event) => {
  const button = event.target.closest("[data-network-topic]");
  if (button) openNetwork(button.dataset.networkTopic);
});
$("#network-map").addEventListener("click", (event) => {
  const mapVerseButton = event.target.closest("[data-network-map-verse]");
  if (mapVerseButton) return openNetworkVerse(mapVerseButton.dataset.networkMapVerse);
  const focusButton = event.target.closest("[data-network-focus]");
  if (focusButton) return openNetwork(focusButton.dataset.networkFocus);
  const branchButton = event.target.closest("[data-network-branch]");
  if (!branchButton || !state.network) return;
  state.network.selectedBranch = branchButton.dataset.networkBranch;
  renderNetwork();
  $("#network-results").scrollIntoView({ behavior: "smooth", block: "start" });
});
$("#network-map").addEventListener("keydown", (event) => {
  const svgNode = event.target.closest?.(".network-svg-node[role='button'], .network-svg-root[role='button']");
  if (!svgNode || !["Enter", " "].includes(event.key)) return;
  event.preventDefault();
  svgNode.click();
});
$("#network-map").addEventListener("toggle", (event) => {
  if (event.target.matches?.(".network-branch-verses") && event.target.open) populateNetworkBranchVerses(event.target);
}, true);
$("#network-results").addEventListener("click", (event) => {
  const verseButton = event.target.closest("[data-network-verse]");
  if (verseButton) openNetworkVerse(verseButton.dataset.networkVerse);
});
$("#network-results").addEventListener("toggle", (event) => {
  if (event.target.matches?.(".network-surah-cluster") && event.target.open) populateNetworkSurahGroup(event.target);
}, true);
$("#network-open-all").addEventListener("click", () => {
  $$("#network-results .network-surah-cluster").forEach((details) => {
    details.open = true;
    populateNetworkSurahGroup(details);
  });
});
$("#network-close-all").addEventListener("click", () => {
  $$("#network-results .network-surah-cluster").forEach((details) => { details.open = false; });
});
$("#open-story-library").addEventListener("click", () => openLibrary("stories"));
$("#library-list").addEventListener("click", (event) => {
  const researchBank = event.target.closest("[data-open-research-bank]");
  if (researchBank) return openResearchBank();
  const libraryMode = event.target.closest("[data-library-mode]");
  if (libraryMode) return openLibrary(libraryMode.dataset.libraryMode);
  const topic = event.target.closest("[data-topic-concept]");
  if (topic) {
    const concept = state.concepts.find((item) => item.id === topic.dataset.topicConcept);
    if (concept) return runStarter(concept.aliases[0] || concept.title);
  }
  const surah = event.target.closest("[data-surah]");
  if (surah) return openSurah(surah.dataset.surah);
  const story = event.target.closest("[data-story]");
  if (story) openStory(story.dataset.story);
});
$("#surah-open-verses").addEventListener("click", openSurahVerses);
$("#surah-panels").addEventListener("click", (event) => {
  const referenceButton = event.target.closest("[data-open-surah-verse]");
  if (referenceButton) return openSurahReference(referenceButton.dataset.openSurahVerse);
  const sendButton = event.target.closest("[data-send-verse-proposal]");
  if (sendButton) return sendLocalVerseProposal(sendButton.dataset.sendVerseProposal, sendButton);
  const deleteButton = event.target.closest("[data-delete-proposal]");
  if (deleteButton) return deleteVerseProposal(deleteButton.dataset.deleteProposal, deleteButton);
});
$("#surah-panels").addEventListener("submit", (event) => {
  const form = event.target.closest("[data-proposal-form]");
  if (!form) return;
  event.preventDefault();
  submitVerseProposal(form);
});
$$("[data-surah-tab]").forEach((button) => button.addEventListener("click", () => {
  state.surahTab = button.dataset.surahTab;
  renderSurah();
}));
$("#story-open-passages").addEventListener("click", openStoryPassages);
$$("[data-story-tab]").forEach((button) => button.addEventListener("click", () => {
  state.storyTab = button.dataset.storyTab;
  renderStory();
}));
$("#story-panels").addEventListener("click", (event) => {
  const reference = event.target.closest("[data-story-verse-id]");
  if (!reference) return;
  const id = reference.dataset.storyVerseId;
  const story = state.selectedStory;
  if (!story) return;
  const record = state.recordById.get(id);
  if (!record) return;
  state.query = story.title;
  state.concept = null;
  state.terms = [];
  state.matches = [resultVerse(record, [{ label: "آیهٔ لنگرِ داستان", type: "exact", source: "پروندهٔ داستان", origin: story.title }])];
  state.shown = PAGE_SIZE;
  state.filter = "all";
  openVerse(id);
});

$("#verse-list").addEventListener("submit", (event) => {
  const form = event.target.closest("[data-proposal-form]");
  if (!form) return;
  event.preventDefault();
  submitVerseProposal(form);
});

$("#verse-list").addEventListener("click", (event) => {
  const sendButton = event.target.closest("[data-send-verse-proposal]");
  if (sendButton) return sendLocalVerseProposal(sendButton.dataset.sendVerseProposal, sendButton);
  const deleteButton = event.target.closest("[data-delete-proposal]");
  if (deleteButton) return deleteVerseProposal(deleteButton.dataset.deleteProposal, deleteButton);
  const inlineTab = event.target.closest("[data-inline-tab]");
  if (inlineTab) {
    state.inlineStudy = { verseId: inlineTab.dataset.inlineVerseId, tab: inlineTab.dataset.inlineTab };
    renderVerseList();
    return;
  }
  const openButton = event.target.closest("[data-open-verse]");
  if (openButton) openVerse(openButton.dataset.openVerse);
});

$("#context-study")?.addEventListener("click", (event) => {
  const selector = event.target.closest("[data-context-study-id]");
  if (!selector) return;
  state.contextVerseId = selector.dataset.contextStudyId;
  renderContextStudy();
});

$("#load-more").addEventListener("click", () => {
  state.shown += PAGE_SIZE;
  renderVerseList();
});

$$(".result-filters button").forEach((button) => button.addEventListener("click", () => {
  state.filter = button.dataset.filter;
  state.shown = PAGE_SIZE;
  renderResults();
}));

$("#detail-panels").addEventListener("click", (event) => {
  const item = event.target.closest("[data-goto-tab]");
  if (!item) return;
  state.detailTab = item.dataset.gotoTab;
  renderDetail();
});
$$("#detail-screen [data-detail-tab]").forEach((button) => button.addEventListener("click", () => {
  state.detailTab = button.dataset.detailTab;
  button.closest(".more-tabs")?.removeAttribute("open");
  renderDetail();
}));

$("#detail-panels").addEventListener("input", (event) => {
  const fieldNote = event.target.closest("[data-field-note]");
  if (fieldNote) saveFieldNote(fieldNote);
});

$("#detail-panels").addEventListener("submit", (event) => {
  const form = event.target.closest("[data-proposal-form]");
  if (!form) return;
  event.preventDefault();
  submitVerseProposal(form);
});

$("#detail-panels").addEventListener("click", (event) => {
  const sendButton = event.target.closest("[data-send-verse-proposal]");
  if (sendButton) return sendLocalVerseProposal(sendButton.dataset.sendVerseProposal, sendButton);
  const tafsirButton = event.target.closest("[data-load-tafsir]");
  if (tafsirButton) return loadDeferredTafsir(tafsirButton.dataset.loadTafsir);
  const deleteButton = event.target.closest("[data-delete-proposal]");
  if (deleteButton) return deleteVerseProposal(deleteButton.dataset.deleteProposal, deleteButton);
  const contextButton = event.target.closest("[data-context-id]");
  if (contextButton) return openVerse(contextButton.dataset.contextId);
  const relatedButton = event.target.closest("[data-related-id]");
  if (relatedButton) return openVerse(relatedButton.dataset.relatedId);
  if (event.target.closest("#save-note")) saveNote();
});

$$("[data-go]").forEach((button) => button.addEventListener("click", () => navigate(button.dataset.go)));
$("#brand-home").addEventListener("click", () => navigate("search"));
$("#save-verse").addEventListener("click", saveCurrentVerse);

function openPrivacyDialog() {
  updateCommunityConsentUI();
  $("#privacy-dialog").showModal();
}

function openCommunityReportDialog(button) {
  $("#community-report-type").value = button.dataset.reportType || "";
  $("#community-report-target-id").value = button.dataset.reportTargetId || "";
  $("#community-report-reference").value = button.dataset.reportReference || "";
  $("#community-report-reason").value = "inappropriate";
  $("#community-report-note").value = "";
  $("#community-report-status").textContent = "";
  $("#community-report-dialog").showModal();
}

$("#community-report-close").addEventListener("click", () => $("#community-report-dialog").close());
$("#community-report-form").addEventListener("submit", (event) => {
  event.preventDefault();
  const reasonSelect = $("#community-report-reason");
  const mailto = communityReportMailto({
    type: $("#community-report-type").value,
    targetId: $("#community-report-target-id").value,
    reference: $("#community-report-reference").value,
    reason: reasonSelect.selectedOptions[0]?.textContent.trim() || "سایر",
    note: $("#community-report-note").value,
  });
  $("#community-report-status").textContent = "برنامهٔ ایمیل باز می‌شود؛ گزارش فقط پس از بررسی و ارسال شما فرستاده خواهد شد.";
  window.location.href = mailto;
});

document.addEventListener("click", (event) => {
  const button = event.target.closest("[data-community-report]");
  if (button) openCommunityReportDialog(button);
});

$("#open-privacy").addEventListener("click", openPrivacyDialog);
document.addEventListener("click", (event) => {
  if (event.target.closest("[data-open-privacy]")) openPrivacyDialog();
});
$("#privacy-community-consent").addEventListener("change", (event) => setCommunityConsent(event.currentTarget.checked));
updateCommunityConsentUI();

$("#open-method").addEventListener("click", () => $("#method-dialog").showModal());
$("#open-sources").addEventListener("click", () => $("#sources-dialog").showModal());
$("#open-admin").addEventListener("click", () => {
  $("#admin-dialog").showModal();
  $("#admin-token").value = sessionStorage.getItem(ADMIN_TOKEN_KEY) || "";
  if (sessionStorage.getItem(ADMIN_TOKEN_KEY)) {
    loadAdminProposals();
    loadAdminTopicProposals();
  }
});
$("#admin-close").addEventListener("click", () => $("#admin-dialog").close());
$("#admin-load").addEventListener("click", loadAdminProposals);
$("#admin-refresh").addEventListener("click", () => {
  loadAdminProposals();
  loadAdminTopicProposals();
});
$("#admin-load-topic-proposals").addEventListener("click", loadAdminTopicProposals);
$("#admin-logout").addEventListener("click", () => {
  sessionStorage.removeItem(ADMIN_TOKEN_KEY);
  $("#admin-token").value = "";
  $("#admin-proposals").replaceChildren();
  $("#admin-topic-proposals").replaceChildren();
  $("#admin-status").textContent = "از بخشِ مدیریت خارج شدید.";
  $("#admin-topic-status").textContent = "";
});
$("#admin-proposals").addEventListener("click", (event) => {
  const card = event.target.closest("[data-admin-proposal-id]");
  if (!card) return;
  if (event.target.closest("[data-admin-save]")) moderateAdminProposal(card, false);
  if (event.target.closest("[data-admin-delete]")) {
    if (window.confirm("این پیشنهاد برای همۀ کاربران حذف شود؟")) moderateAdminProposal(card, true);
  }
});
$("#admin-topic-proposals").addEventListener("click", (event) => {
  const card = event.target.closest("[data-admin-topic-proposal-id]");
  if (!card) return;
  if (event.target.closest("[data-admin-topic-save]")) moderateAdminTopicProposal(card, false);
  if (event.target.closest("[data-admin-topic-delete]")) {
    if (window.confirm("این مجموعهٔ پیشنهاد موضوعی حذف شود؟")) moderateAdminTopicProposal(card, true);
  }
});
window.addEventListener("popstate", restoreFromHistory);
window.addEventListener("online", () => {
  refreshPublicProposals();
  syncTopicProposalQueue();
  refreshApprovedTopicProposals();
});

if ("serviceWorker" in navigator && /^(https?:)$/.test(location.protocol)) {
  window.addEventListener("load", () => navigator.serviceWorker.register("sw.js").catch(() => {}));
}

loadData().then(() => {
  if (!location.hash) history.replaceState({ screen: "search" }, "", location.pathname);
  restoreFromHistory();
}).catch(() => {
  $("#search-status").textContent = "متن یا راهنمای پژوهش در دسترس نیست؛ دوباره تلاش کنید.";
});
