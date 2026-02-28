<script setup>
import { ref, reactive, onMounted, computed, watch } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import axios from 'axios'

const API_BASE = 'http://localhost:8000/api/entities'

const translations = {
  en: {
    appTitle: 'StoryMaker',
    appSubtitle: 'An aesthetic desk for your book worlds.',
    tabs: {
      worlds: 'Worlds',
      books: 'Books',
      characters: 'Characters',
      locations: 'Locations',
      magic: 'Magic',
      timelines: 'Timelines',
      races: 'Races',
      relationships: 'Relationships'
    },
    headerDescription:
      'A soft, minimal canvas to keep your fictional universe feeling cohesive and alive.',
    worldFilter: 'World filter',
    allWorlds: 'All worlds',
    bookFilter: 'Book filter',
    allBooks: 'All books',
    loading: 'Loading your universe…',
    tipTitle: 'Tip',
    tipBody:
      'Start with a world moodboard, then layer in books, characters, and the places they haunt.',
    worlds: {
      title: 'Worlds',
      formTitleNew: 'New world',
      formTitleEdit: 'Edit world',
      formSubtitle: 'Mood, texture, and a one‑line compass.',
      name: 'Name',
      aesthetic: 'Aesthetic',
      description: 'Description',
      descriptionPlaceholder: 'A one‑paragraph moodboard for this world.',
      aestheticPlaceholder: 'soft neon, rain‑soaked alleys, old jazz',
      add: 'Add world',
      save: 'Save changes',
      clear: 'Clear',
      pill: 'World'
    },
    books: {
      title: 'Books',
      formTitleNew: 'New book',
      formTitleEdit: 'Edit book',
      formSubtitle: 'Titles, genre, synopsis, status, world, and notes.',
      titleLabel: 'Final title',
      titleWorking: 'Working title',
      genre: 'Genre',
      subgenres: 'Subgenres',
      targetAudience: 'Target audience',
      tagline: 'Tagline',
      moodPalette: 'Mood palette',
      synopsis: 'Synopsis',
      synopsisVersions: 'Synopsis versions',
      summary: 'Short summary',
      status: 'Status',
      startDate: 'Start date',
      deadline: 'Deadline',
      completionDate: 'Completion date',
      world: 'Main world',
      cover: 'Cover (image URL)',
      authorNotes: "Author's notes",
      mainStorylines: 'Main storylines',
      chapters: 'Chapters',
      addStoryline: 'Add storyline',
      addChapter: 'Add chapter',
      storylineName: 'Storyline name',
      chapterTitle: 'Chapter title',
      taglinePlaceholder: 'A one‑sentence hook.',
      moodPlaceholder: 'ochre, storm‑blue, candlelight',
      unattached: 'Unattached',
      add: 'Add book',
      save: 'Save changes',
      clear: 'Clear',
      pill: 'Book',
      palettePrefix: 'Palette · '
    },
    characters: {
      title: 'Characters',
      formTitleNew: 'New character',
      formTitleEdit: 'Edit character',
      formSubtitle: 'A deep dossier for how this person lives on the page.',
      name: 'Display name',
      firstName: 'First name',
      nickname: 'Nickname',
      fullName: 'Full name',
      abbreviations: 'Abbreviations',
      nameExplanation: 'Name explanation',
      pronouns: 'Pronouns',
      age: 'Age',
      species: 'Species',
      role: 'Role',
      aestheticTags: 'Aesthetic tags',
      pictures: 'Pictures (one URL or note per line)',
      videos: 'Short video clips (one URL per line)',
      physicalDescription: 'Physical description',
      personality: 'Characteristics (traits, beliefs, habits)',
      biography: 'Biography',
      geography: 'Geography (where they live / have been)',
      occupation: 'Occupation / profession',
      skills: 'Skills',
      relatedCharacters: 'Related characters (relationships, connections)',
      magicalAbilities: 'Magical abilities',
      status: 'Status (alive, dead, missing…)',
      authorNotes: 'Author notes',
      authorNotesTags: 'Author note tags',
      generalDescription: 'Character description (everything in one place)',
      keyEvents: 'Key events related to the character',
      goalsMotives: 'Goals and motives',
      addGoal: 'Add goal',
      uploadImage: 'Upload image',
      bookIdsHint: 'Hold Ctrl/Cmd to select multiple books.',
      accentColor: 'Accent color',
      book: 'Belongs to book',
      description: 'Legacy description',
      rolePlaceholder: 'runaway heir, tired healer…',
      tagsPlaceholder: 'ink‑stained hands, chipped mug…',
      accentPlaceholder: '#7C3AED',
      unattached: 'Unattached',
      add: 'Add character',
      save: 'Save changes',
      clear: 'Clear'
    },
    locations: {
      title: 'Locations',
      formTitleNew: 'New location',
      formTitleEdit: 'Edit location',
      formSubtitle: 'The mood in the air when they arrive.',
      name: 'Name',
      vibe: 'Vibe',
      aestheticTags: 'Aesthetic tags',
      accentColor: 'Accent color',
      book: 'Belongs to book',
      description: 'Description',
      vibePlaceholder: 'soft fog, neon rain…',
      accentPlaceholder: '#22C55E',
      unattached: 'Unattached',
      add: 'Add location',
      save: 'Save changes',
      clear: 'Clear'
    },
    magic: {
      title: 'Magic Systems',
      formTitleNew: 'New magic system',
      formTitleEdit: 'Edit magic system',
      formSubtitle: 'Principles, costs, and the look of power.',
      name: 'Name',
      world: 'World',
      aestheticTags: 'Aesthetic tags',
      accentColor: 'Accent color',
      corePrinciples: 'Core principles',
      limitations: 'Limitations & cost',
      costSummary: 'Cost summary',
      costPlaceholder: 'Memory, blood, time, names…',
      accentPlaceholder: '#38BDF8',
      unattached: 'Unattached',
      add: 'Add magic system',
      save: 'Save changes',
      clear: 'Clear'
    },
    timelines: {
      title: 'Timelines',
      formTitleNew: 'New timeline',
      formTitleEdit: 'Edit timeline',
      formSubtitle: 'Eras, arcs, and how history feels.',
      name: 'Name',
      era: 'Era',
      world: 'World',
      aestheticTags: 'Aesthetic tags',
      description: 'Description',
      eraPlaceholder: 'Age of Glass, The Sundering…',
      unattached: 'Unattached',
      add: 'Add timeline',
      save: 'Save changes',
      clear: 'Clear',
      pill: 'Timeline'
    },
    relationships: {
      title: 'Relationship Map',
      formTitleNew: 'New relationship',
      formTitleEdit: 'Edit relationship',
      formSubtitle: 'How characters orbit, clash, and care.',
      from: 'From',
      to: 'To',
      label: 'Label',
      labelPlaceholder: 'enemies to lovers, found family…',
      intensity: 'Intensity (1–10)',
      tags: 'Aesthetic tags',
      notes: 'Notes',
      selectCharacter: 'Select character',
      add: 'Add relationship',
      save: 'Save changes',
      clear: 'Clear',
      graphTitle: 'Graph view',
      graphSubtitle: 'Characters arranged in a circle; lines show intensity‑weighted relationships.',
      listTitle: 'Connections',
      listSubtitle: 'Filtered by book/world above.',
      unnamed: 'Unnamed connection'
    },
    races: {
      title: 'Races',
      formTitleNew: 'New race',
      formTitleEdit: 'Edit race',
      formSubtitle: 'People and species: origin, appearance, culture, homeworld.',
      name: 'Name of the race / people',
      description: 'Description',
      origin: 'Origin',
      appearance: 'Appearance',
      physiology: 'Physiology',
      cultureTraditions: 'Culture & traditions',
      socialStructure: 'Social structure',
      relationsWithOtherRaces: 'Relations with other races',
      homeWorld: 'Homeworld',
      homeRegion: 'Home region / location',
      language: 'Language',
      famousRepresentatives: 'Famous representatives',
      add: 'Add race',
      save: 'Save changes',
      clear: 'Clear',
      pill: 'Race',
      unattached: 'None'
    },
    controls: {
      clear: 'Clear'
    },
    errors: {
      load: 'Failed to load your universe.',
      saveWorld: 'Could not save world.',
      deleteWorld: 'Could not delete world.',
      saveBook: 'Could not save book.',
      deleteBook: 'Could not delete book.',
      saveCharacter: 'Could not save character.',
      deleteCharacter: 'Could not delete character.',
      saveLocation: 'Could not save location.',
      deleteLocation: 'Could not delete location.',
      saveMagic: 'Could not save magic system.',
      deleteMagic: 'Could not delete magic system.',
      saveTimeline: 'Could not save timeline.',
      deleteTimeline: 'Could not delete timeline.',
      saveRelationship: 'Could not save relationship.',
      deleteRelationship: 'Could not delete relationship.',
      saveRace: 'Could not save race.',
      deleteRace: 'Could not delete race.'
    },
    languageToggle: 'RU',
    languageLabel: 'Interface language',
    navToggleTitle: 'Toggle navigation width',
    createMenuTitle: 'Create entity…'
  },
  ru: {
    appTitle: 'StoryMaker',
    appSubtitle: 'Эстетический рабочий стол для ваших книжных миров.',
    tabs: {
      worlds: 'Миры',
      books: 'Книги',
      characters: 'Персонажи',
      locations: 'Локации',
      magic: 'Магия',
      timelines: 'Хронологии',
      races: 'Расы',
      relationships: 'Связи'
    },
    headerDescription:
      'Мягкое минималистичное полотно, чтобы ваш вымышленный мир оставался цельным и живым.',
    worldFilter: 'Фильтр по миру',
    allWorlds: 'Все миры',
    bookFilter: 'Фильтр по книге',
    allBooks: 'Все книги',
    loading: 'Загружаем вашу вселенную…',
    tipTitle: 'Подсказка',
    tipBody:
      'Начните с мудборда мира, затем добавьте книги, персонажей и места, где они обитают.',
    worlds: {
      title: 'Миры',
      formTitleNew: 'Новый мир',
      formTitleEdit: 'Редактировать мир',
      formSubtitle: 'Настроение, фактура и одна направляющая фраза.',
      name: 'Название',
      aesthetic: 'Эстетика',
      description: 'Описание',
      descriptionPlaceholder: 'Небольшой абзац‑мудборд для этого мира.',
      aestheticPlaceholder: 'мягкий неон, мокрые переулки, старый джаз',
      add: 'Добавить мир',
      save: 'Сохранить',
      clear: 'Очистить',
      pill: 'Мир'
    },
    books: {
      title: 'Книги',
      formTitleNew: 'Новая книга',
      formTitleEdit: 'Редактировать книгу',
      formSubtitle: 'Названия, жанр, синопсис, статус, мир и заметки.',
      titleLabel: 'Финальное название',
      titleWorking: 'Рабочее название',
      genre: 'Жанр',
      subgenres: 'Поджанры',
      targetAudience: 'Целевая аудитория',
      tagline: 'Теглайн',
      moodPalette: 'Палитра настроения',
      synopsis: 'Синопсис',
      synopsisVersions: 'Версии синопсиса',
      summary: 'Краткое содержание',
      status: 'Статус',
      startDate: 'Дата начала',
      deadline: 'Дедлайн',
      completionDate: 'Дата завершения',
      world: 'Основной мир',
      cover: 'Обложка (URL изображения)',
      authorNotes: 'Авторские заметки',
      mainStorylines: 'Основные сюжетные линии',
      chapters: 'Главы',
      addStoryline: 'Добавить сюжетную линию',
      addChapter: 'Добавить главу',
      storylineName: 'Название сюжетной линии',
      chapterTitle: 'Название главы',
      taglinePlaceholder: 'Крючок в одном предложении.',
      moodPlaceholder: 'охра, грозовой синий, свечи',
      unattached: 'Без мира',
      add: 'Добавить книгу',
      save: 'Сохранить',
      clear: 'Очистить',
      pill: 'Книга',
      palettePrefix: 'Палитра · '
    },
    characters: {
      title: 'Персонажи',
      formTitleNew: 'Новый персонаж',
      formTitleEdit: 'Редактировать персонажа',
      formSubtitle: 'Подробное досье, чтобы персонаж жил на странице.',
      name: 'Отображаемое имя',
      firstName: 'Имя',
      nickname: 'Прозвище',
      fullName: 'Полное имя',
      abbreviations: 'Сокращения',
      nameExplanation: 'Объяснение имени',
      pronouns: 'Местоимения',
      age: 'Возраст',
      species: 'Вид / раса',
      role: 'Роль',
      aestheticTags: 'Эстетические теги',
      pictures: 'Картинки (по ссылке или заметкой в строке)',
      videos: 'Короткие видеоклипы (по ссылке, по одному в строке)',
      physicalDescription: 'Внешность (рост, телосложение, черты)',
      personality: 'Характер (черты, убеждения, привычки)',
      biography: 'Биография',
      geography: 'География (где живёт / где бывал)',
      occupation: 'Род занятий / профессия',
      skills: 'Умения и навыки',
      relatedCharacters: 'Связанные персонажи (отношения, связи)',
      magicalAbilities: 'Магические способности',
      status: 'Статус (жив, мёртв, пропал…)',
      authorNotes: 'Авторские заметки',
      authorNotesTags: 'Теги заметок',
      generalDescription: 'Описание персонажа (всё в одном поле)',
      keyEvents: 'Ключевые события, связанные с персонажем',
      goalsMotives: 'Цели и мотивы',
      addGoal: 'Добавить цель',
      uploadImage: 'Загрузить изображение',
      bookIdsHint: 'Удерживайте Ctrl/Cmd для выбора нескольких книг.',
      accentColor: 'Акцентный цвет',
      book: 'Книга',
      description: 'Старое описание',
      rolePlaceholder: 'принц‑беглец, уставший целитель…',
      tagsPlaceholder: 'руки в чернилах, отколотая кружка…',
      accentPlaceholder: '#7C3AED',
      unattached: 'Без книги',
      add: 'Добавить персонажа',
      save: 'Сохранить',
      clear: 'Очистить'
    },
    locations: {
      title: 'Локации',
      formTitleNew: 'Новая локация',
      formTitleEdit: 'Редактировать локацию',
      formSubtitle: 'Настроение воздуха, когда они приходят.',
      name: 'Название',
      vibe: 'Атмосфера',
      aestheticTags: 'Эстетические теги',
      accentColor: 'Акцентный цвет',
      book: 'Книга',
      description: 'Описание',
      vibePlaceholder: 'мягкий туман, неоновый дождь…',
      accentPlaceholder: '#22C55E',
      unattached: 'Без книги',
      add: 'Добавить локацию',
      save: 'Сохранить',
      clear: 'Очистить'
    },
    magic: {
      title: 'Магические системы',
      formTitleNew: 'Новая система магии',
      formTitleEdit: 'Редактировать систему магии',
      formSubtitle: 'Принципы, цена и визуальный образ силы.',
      name: 'Название',
      world: 'Мир',
      aestheticTags: 'Эстетические теги',
      accentColor: 'Акцентный цвет',
      corePrinciples: 'Основные принципы',
      limitations: 'Ограничения и цена',
      costSummary: 'Кратко о цене',
      costPlaceholder: 'память, кровь, время, имена…',
      accentPlaceholder: '#38BDF8',
      unattached: 'Без мира',
      add: 'Добавить систему магии',
      save: 'Сохранить',
      clear: 'Очистить'
    },
    timelines: {
      title: 'Хронологии',
      formTitleNew: 'Новая хронология',
      formTitleEdit: 'Редактировать хронологию',
      formSubtitle: 'Эпохи, арки и то, как ощущается история.',
      name: 'Название',
      era: 'Эпоха',
      world: 'Мир',
      aestheticTags: 'Эстетические теги',
      description: 'Описание',
      eraPlaceholder: 'Эпоха стекла, Раскол…',
      unattached: 'Без мира',
      add: 'Добавить хронологию',
      save: 'Сохранить',
      clear: 'Очистить',
      pill: 'Хронология'
    },
    relationships: {
      title: 'Карта связей',
      formTitleNew: 'Новая связь',
      formTitleEdit: 'Редактировать связь',
      formSubtitle: 'Как персонажи вращаются, сталкиваются и заботятся.',
      from: 'От',
      to: 'К',
      label: 'Метка',
      labelPlaceholder: 'враги до любовников, найденная семья…',
      intensity: 'Интенсивность (1–10)',
      tags: 'Эстетические теги',
      notes: 'Заметки',
      selectCharacter: 'Выберите персонажа',
      add: 'Добавить связь',
      save: 'Сохранить',
      clear: 'Очистить',
      graphTitle: 'Граф связей',
      graphSubtitle: 'Персонажи по кругу; линии показывают силу связи.',
      listTitle: 'Связи',
      listSubtitle: 'Фильтруются по миру и книге выше.',
      unnamed: 'Без названия'
    },
    races: {
      title: 'Расы',
      formTitleNew: 'Новая раса',
      formTitleEdit: 'Редактировать расу',
      formSubtitle: 'Народы и виды: происхождение, внешность, культура, мир.',
      name: 'Название расы / народа',
      description: 'Описание',
      origin: 'Происхождение',
      appearance: 'Внешность',
      physiology: 'Физиология',
      cultureTraditions: 'Культура и традиции',
      socialStructure: 'Социальная структура',
      relationsWithOtherRaces: 'Отношения с другими расами',
      homeWorld: 'Родной мир',
      homeRegion: 'Регион / локация',
      language: 'Язык',
      famousRepresentatives: 'Известные представители',
      add: 'Добавить расу',
      save: 'Сохранить',
      clear: 'Очистить',
      pill: 'Раса',
      unattached: 'Нет'
    },
    controls: {
      clear: 'Очистить'
    },
    errors: {
      load: 'Не удалось загрузить вселенную.',
      saveWorld: 'Не удалось сохранить мир.',
      deleteWorld: 'Не удалось удалить мир.',
      saveBook: 'Не удалось сохранить книгу.',
      deleteBook: 'Не удалось удалить книгу.',
      saveCharacter: 'Не удалось сохранить персонажа.',
      deleteCharacter: 'Не удалось удалить персонажа.',
      saveLocation: 'Не удалось сохранить локацию.',
      deleteLocation: 'Не удалось удалить локацию.',
      saveMagic: 'Не удалось сохранить систему магии.',
      deleteMagic: 'Не удалось удалить систему магии.',
      saveTimeline: 'Не удалось сохранить хронологию.',
      deleteTimeline: 'Не удалось удалить хронологию.',
      saveRelationship: 'Не удалось сохранить связь.',
      deleteRelationship: 'Не удалось удалить связь.',
      saveRace: 'Не удалось сохранить расу.',
      deleteRace: 'Не удалось удалить расу.'
    },
    languageToggle: 'EN',
    languageLabel: 'Язык интерфейса',
    navToggleTitle: 'Свернуть/развернуть навигацию',
    createMenuTitle: 'Создать сущность…'
  }
}

const lang = ref(localStorage.getItem('storymaker_lang') || 'en')
const navExpanded = ref(true)
const showCreateMenu = ref(false)
const activeForm = ref(null)

const route = useRoute()
const router = useRouter()

const tr = computed(() => translations[lang.value])

function switchLang() {
  lang.value = lang.value === 'en' ? 'ru' : 'en'
  localStorage.setItem('storymaker_lang', lang.value)
}

function toggleNav() {
  navExpanded.value = !navExpanded.value
}

function toggleCreateMenu() {
  showCreateMenu.value = !showCreateMenu.value
}

function createAndGo(tab) {
  resetForms()
  showCreateMenu.value = false
  if (tab === 'characters') {
    router.push({ name: 'characterNew' })
    return
  }
  activeForm.value = tab
  activeTab.value = tab
}

function closeForm() {
  activeForm.value = null
  resetForms()
}

const activeTab = computed({
  get() {
    return route.name || 'worlds'
  },
  set(val) {
    if (val && val !== route.name) {
      router.push({ name: val })
    }
  }
})

const loading = ref(false)
const error = ref(null)

const worlds = ref([])
const books = ref([])
const characters = ref([])
const locations = ref([])
const magicSystems = ref([])
const timelines = ref([])
const races = ref([])
const languages = ref([])
const relationships = ref([])

const worldFilter = ref(null)
const bookFilter = ref(null)
const charPicsInput = ref(null)
const charVideosInput = ref(null)

const worldForm = reactive({
  id: null,
  name: '',
  aesthetic: '',
  description: ''
})

const bookForm = reactive({
  id: null,
  title: '',
  title_working: '',
  genre: '',
  subgenres: '',
  target_audience: '',
  tagline: '',
  mood_palette: '',
  synopsis: '',
  synopsis_versions: '',
  summary: '',
  status: '',
  start_date: '',
  deadline: '',
  completion_date: '',
  world_id: null,
  cover: '',
  author_notes: '',
  storylines: [],
  chapters: [],
  character_ids: []
})

const CHARACTER_EMPTY = {
  id: null, name: '', first_name: '', nickname: '', full_name: '',
  abbreviations: '', abbreviations_note: '', name_explanation: '',
  gender: '', pronouns: '',
  age: '', age_category: '', date_of_birth: '', zodiac_sign: '', epoch: '',
  type_race: '', species: '', role: '',
  aesthetic_tags: '', color_accent: '',
  pictures: '', videos: '', appearance: '', physical_description: '',
  personality: '', character_traits: '', strengths: '', weaknesses: '',
  fears_phobias: '', beliefs_principles: '', habits_gestures: '', interests_hobbies: '',
  biography: '', geography: '', occupation: '', skills: '',
  magical_abilities: '', status: '',
  character_arc: '', starting_point: '', end_point: '', key_arc_turns: '',
  related_characters: '', key_events: '', scenes: '', magic_notes: '', spells: '', items: '',
  author_notes: '', author_notes_tags: '', general_description: '',
  book_ids: [], goals: []
}

const characterForm = reactive({ ...CHARACTER_EMPTY })

const locationForm = reactive({
  id: null,
  name: '',
  vibe: '',
  aesthetic_tags: '',
  description: '',
  color_accent: '',
  book_id: null
})

const magicForm = reactive({
  id: null,
  name: '',
  aesthetic_tags: '',
  core_principles: '',
  limitations: '',
  cost: '',
  color_accent: '',
  world_id: null
})

const timelineForm = reactive({
  id: null,
  name: '',
  era: '',
  aesthetic_tags: '',
  description: '',
  world_id: null
})

const relationshipForm = reactive({
  id: null,
  label: '',
  aesthetic_tags: '',
  intensity: null,
  notes: '',
  source_character_id: null,
  target_character_id: null
})

const raceForm = reactive({
  id: null,
  name: '',
  description: '',
  origin: '',
  appearance: '',
  physiology: '',
  culture_traditions: '',
  social_structure: '',
  relations_with_other_races: '',
  home_world_id: null,
  home_location_id: null,
  language_id: null,
  character_ids: []
})

function resetForms() {
  Object.assign(worldForm, { id: null, name: '', aesthetic: '', description: '' })
  Object.assign(bookForm, {
    id: null,
    title: '',
    title_working: '',
    genre: '',
    subgenres: '',
    target_audience: '',
    tagline: '',
    mood_palette: '',
    synopsis: '',
    synopsis_versions: '',
    summary: '',
    status: '',
    start_date: '',
    deadline: '',
    completion_date: '',
    world_id: null,
    cover: '',
    author_notes: '',
    storylines: [],
    chapters: [],
    character_ids: []
  })
  Object.assign(characterForm, { ...CHARACTER_EMPTY })
  Object.assign(locationForm, {
    id: null,
    name: '',
    vibe: '',
    aesthetic_tags: '',
    description: '',
    color_accent: '',
    book_id: null
  })
  Object.assign(magicForm, {
    id: null,
    name: '',
    aesthetic_tags: '',
    core_principles: '',
    limitations: '',
    cost: '',
    color_accent: '',
    world_id: null
  })
  Object.assign(timelineForm, {
    id: null,
    name: '',
    era: '',
    aesthetic_tags: '',
    description: '',
    world_id: null
  })
  Object.assign(relationshipForm, {
    id: null,
    label: '',
    aesthetic_tags: '',
    intensity: null,
    notes: '',
    source_character_id: null,
    target_character_id: null
  })
  Object.assign(raceForm, {
    id: null,
    name: '',
    description: '',
    origin: '',
    appearance: '',
    physiology: '',
    culture_traditions: '',
    social_structure: '',
    relations_with_other_races: '',
    home_world_id: null,
    home_location_id: null,
    language_id: null,
    character_ids: []
  })
}

async function loadAll() {
  loading.value = true
  error.value = null
  try {
    const [w, b, c, l, m, t, racesRes, langRes, r] = await Promise.all([
      axios.get(`${API_BASE}/worlds`),
      axios.get(`${API_BASE}/books`),
      axios.get(`${API_BASE}/characters`),
      axios.get(`${API_BASE}/locations`),
      axios.get(`${API_BASE}/magic-systems`),
      axios.get(`${API_BASE}/timelines`),
      axios.get(`${API_BASE}/races`),
      axios.get(`${API_BASE}/languages`),
      axios.get(`${API_BASE}/relationships`)
    ])
    worlds.value = w.data
    books.value = b.data
    characters.value = c.data
    locations.value = l.data
    magicSystems.value = m.data
    timelines.value = t.data
    races.value = racesRes.data
    languages.value = langRes.data
    relationships.value = r.data
  } catch (e) {
    error.value = e?.message ?? tr.value.errors.load
  } finally {
    loading.value = false
  }
}

async function saveWorld() {
  try {
    const payload = {
      name: worldForm.name,
      aesthetic: worldForm.aesthetic || null,
      description: worldForm.description || null
    }
    if (worldForm.id) {
      await axios.put(`${API_BASE}/worlds/${worldForm.id}`, payload)
    } else {
      await axios.post(`${API_BASE}/worlds`, payload)
    }
    resetForms()
    activeForm.value = null
    await loadAll()
  } catch (e) {
    error.value = e?.message ?? tr.value.errors.saveWorld
  }
}

async function deleteWorld(id) {
  try {
    await axios.delete(`${API_BASE}/worlds/${id}`)
    if (worldForm.id === id) resetForms()
    await loadAll()
  } catch (e) {
    error.value = e?.message ?? tr.value.errors.deleteWorld
  }
}

async function saveBook() {
  try {
    const payload = {
      title: bookForm.title,
      title_working: bookForm.title_working || null,
      genre: bookForm.genre || null,
      subgenres: bookForm.subgenres || null,
      target_audience: bookForm.target_audience || null,
      tagline: bookForm.tagline || null,
      mood_palette: bookForm.mood_palette || null,
      synopsis: bookForm.synopsis || null,
      synopsis_versions: bookForm.synopsis_versions || null,
      summary: bookForm.summary || null,
      status: bookForm.status || null,
      start_date: bookForm.start_date || null,
      deadline: bookForm.deadline || null,
      completion_date: bookForm.completion_date || null,
      world_id: bookForm.world_id || null,
      cover: bookForm.cover || null,
      author_notes: bookForm.author_notes || null
    }
    if (bookForm.id) {
      await axios.put(`${API_BASE}/books/${bookForm.id}`, payload)
    } else {
      await axios.post(`${API_BASE}/books`, payload)
    }
    resetForms()
    activeForm.value = null
    await loadAll()
  } catch (e) {
    error.value = e?.message ?? tr.value.errors.saveBook
  }
}

async function deleteBook(id) {
  try {
    await axios.delete(`${API_BASE}/books/${id}`)
    if (bookForm.id === id) resetForms()
    await loadAll()
  } catch (e) {
    error.value = e?.message ?? tr.value.errors.deleteBook
  }
}

const bookStorylineNew = ref({ name: '', description: '' })
const bookChapterNew = ref({ title: '', summary: '' })

async function addBookStoryline() {
  if (!bookForm.id || !bookStorylineNew.value.name?.trim()) return
  try {
    const res = await axios.post(`${API_BASE}/books/${bookForm.id}/storylines`, {
      name: bookStorylineNew.value.name.trim(),
      description: bookStorylineNew.value.description?.trim() || null,
      sort_order: bookForm.storylines.length
    })
    bookForm.storylines.push(res.data)
    bookStorylineNew.value = { name: '', description: '' }
  } catch (e) {
    error.value = e?.message ?? 'Could not add storyline.'
  }
}

async function deleteBookStoryline(storylineId) {
  if (!bookForm.id) return
  try {
    await axios.delete(`${API_BASE}/books/${bookForm.id}/storylines/${storylineId}`)
    bookForm.storylines = bookForm.storylines.filter(s => s.id !== storylineId)
  } catch (e) {
    error.value = e?.message ?? 'Could not delete storyline.'
  }
}

async function addBookChapter() {
  if (!bookForm.id || !bookChapterNew.value.title?.trim()) return
  try {
    const res = await axios.post(`${API_BASE}/books/${bookForm.id}/chapters`, {
      title: bookChapterNew.value.title.trim(),
      summary: bookChapterNew.value.summary?.trim() || null,
      sort_order: bookForm.chapters.length
    })
    bookForm.chapters.push(res.data)
    bookChapterNew.value = { title: '', summary: '' }
  } catch (e) {
    error.value = e?.message ?? 'Could not add chapter.'
  }
}

async function deleteBookChapter(chapterId) {
  if (!bookForm.id) return
  try {
    await axios.delete(`${API_BASE}/books/${bookForm.id}/chapters/${chapterId}`)
    bookForm.chapters = bookForm.chapters.filter(c => c.id !== chapterId)
  } catch (e) {
    error.value = e?.message ?? 'Could not delete chapter.'
  }
}

async function saveCharacter() {
  try {
    const payload = { name: characterForm.name, book_ids: characterForm.book_ids?.length ? characterForm.book_ids : [] }
    const textFields = [
      'first_name','nickname','full_name','abbreviations','abbreviations_note','name_explanation',
      'gender','pronouns','age','age_category','date_of_birth','zodiac_sign','epoch',
      'type_race','species','role','aesthetic_tags','color_accent',
      'pictures','videos','appearance','physical_description',
      'personality','character_traits','strengths','weaknesses',
      'fears_phobias','beliefs_principles','habits_gestures','interests_hobbies',
      'biography','geography','occupation','skills','magical_abilities','status',
      'character_arc','starting_point','end_point','key_arc_turns',
      'related_characters','key_events','scenes','magic_notes','spells','items',
      'author_notes','author_notes_tags','general_description'
    ]
    for (const f of textFields) payload[f] = characterForm[f] || null

    let characterId = characterForm.id
    if (characterForm.id) {
      await axios.put(`${API_BASE}/characters/${characterForm.id}`, payload)
      for (const goal of characterForm.goals) {
        if (goal.id && goal.content != null) {
          await axios.put(`${API_BASE}/characters/${characterForm.id}/goals/${goal.id}`, { content: goal.content })
        }
      }
    } else {
      const { data } = await axios.post(`${API_BASE}/characters`, payload)
      characterId = data.id
      for (const goal of characterForm.goals.filter(g => !g.id)) {
        if (!goal.content?.trim()) continue
        await axios.post(`${API_BASE}/characters/${characterId}/goals`, { content: goal.content.trim() })
      }
    }
    resetForms()
    activeForm.value = null
    await loadAll()
    if (characterId) router.push({ name: 'characterDetail', params: { id: characterId } })
  } catch (e) {
    error.value = e?.message ?? tr.value.errors.saveCharacter
  }
}

async function deleteCharacter(id) {
  try {
    await axios.delete(`${API_BASE}/characters/${id}`)
    if (characterForm.id === id) resetForms()
    await loadAll()
  } catch (e) {
    error.value = e?.message ?? tr.value.errors.deleteCharacter
  }
}

async function addCharacterGoal() {
  if (characterForm.id) {
    try {
      const { data } = await axios.post(`${API_BASE}/characters/${characterForm.id}/goals`, {
        content: ''
      })
      characterForm.goals.push({
        id: data.id,
        character_id: data.character_id,
        content: data.content || '',
        sort_order: data.sort_order ?? 0
      })
    } catch (e) {
      error.value = e?.message ?? tr.value.errors.saveCharacter
    }
  } else {
    characterForm.goals.push({ content: '' })
  }
}

async function removeCharacterGoal(index) {
  const goal = characterForm.goals[index]
  if (goal.id && characterForm.id) {
    try {
      await axios.delete(`${API_BASE}/characters/${characterForm.id}/goals/${goal.id}`)
    } catch (e) {
      error.value = e?.message ?? tr.value.errors.deleteCharacter
    }
  }
  characterForm.goals.splice(index, 1)
}

async function uploadCharacterImage(event) {
  const file = event.target?.files?.[0]
  if (!file) return
  try {
    const formData = new FormData()
    formData.append('file', file)
    const { data } = await axios.post('http://localhost:8000/api/upload/image', formData, {
      headers: { 'Content-Type': 'multipart/form-data' }
    })
    const url = data.url
    const base = 'http://localhost:8000'
    const fullUrl = url.startsWith('http') ? url : `${base}${url}`
    characterForm.pictures = characterForm.pictures
      ? characterForm.pictures.trimEnd() + '\n' + fullUrl
      : fullUrl
  } catch (e) {
    error.value = e?.response?.data?.detail ?? e?.message ?? 'Upload failed'
  }
  event.target.value = ''
}

function triggerCharPicsUpload() {
  charPicsInput.value?.click()
}

async function uploadCharacterVideo(event) {
  const file = event.target?.files?.[0]
  if (!file) return
  try {
    const formData = new FormData()
    formData.append('file', file)
    const { data } = await axios.post('http://localhost:8000/api/upload/video', formData, {
      headers: { 'Content-Type': 'multipart/form-data' }
    })
    const url = data.url
    const base = 'http://localhost:8000'
    const fullUrl = url.startsWith('http') ? url : `${base}${url}`
    characterForm.videos = characterForm.videos
      ? characterForm.videos.trimEnd() + '\n' + fullUrl
      : fullUrl
  } catch (e) {
    error.value = e?.response?.data?.detail ?? e?.message ?? 'Upload failed'
  }
  event.target.value = ''
}

function triggerCharVideosUpload() {
  charVideosInput.value?.click()
}

const API_ORIGIN = 'http://localhost:8000'
function characterPictureUrls(character) {
  const raw = character?.pictures?.trim()
  if (!raw) return []
  const lines = raw.split(/\r?\n/).map(l => l.trim()).filter(Boolean)
  return lines.map(line => {
    if (line.startsWith('http://') || line.startsWith('https://')) return line
    return `${API_ORIGIN}${line.startsWith('/') ? '' : '/'}${line}`
  })
}

const characterCardPhotoIndex = ref({})
const currentCharacterPhotoIndex = ref(0)

function cardPhotoIndexFor(character) {
  const urls = characterPictureUrls(character)
  if (!urls.length) return 0
  const raw = characterCardPhotoIndex.value[character.id] ?? 0
  return Math.min(Math.max(raw, 0), urls.length - 1)
}

function currentCardPhotoUrl(character) {
  const urls = characterPictureUrls(character)
  if (!urls.length) return null
  return urls[cardPhotoIndexFor(character)]
}

function nextCardPhoto(character) {
  const urls = characterPictureUrls(character)
  if (urls.length <= 1) return
  const current = cardPhotoIndexFor(character)
  const next = (current + 1) % urls.length
  characterCardPhotoIndex.value = { ...characterCardPhotoIndex.value, [character.id]: next }
}

function prevCardPhoto(character) {
  const urls = characterPictureUrls(character)
  if (urls.length <= 1) return
  const current = cardPhotoIndexFor(character)
  const next = (current - 1 + urls.length) % urls.length
  characterCardPhotoIndex.value = { ...characterCardPhotoIndex.value, [character.id]: next }
}

function firstCharacterPicture(character) {
  const urls = characterPictureUrls(character)
  return urls.length ? urls[0] : null
}

const currentCharacterPhotoUrl = computed(() => {
  if (!currentCharacter.value) return null
  const urls = characterPictureUrls(currentCharacter.value)
  if (!urls.length) return null
  const idx = Math.min(Math.max(currentCharacterPhotoIndex.value, 0), urls.length - 1)
  return urls[idx]
})

function nextCurrentCharacterPhoto() {
  if (!currentCharacter.value) return
  const urls = characterPictureUrls(currentCharacter.value)
  if (urls.length <= 1) return
  const current = Math.min(Math.max(currentCharacterPhotoIndex.value, 0), urls.length - 1)
  currentCharacterPhotoIndex.value = (current + 1) % urls.length
}

function prevCurrentCharacterPhoto() {
  if (!currentCharacter.value) return
  const urls = characterPictureUrls(currentCharacter.value)
  if (urls.length <= 1) return
  const current = Math.min(Math.max(currentCharacterPhotoIndex.value, 0), urls.length - 1)
  currentCharacterPhotoIndex.value = (current - 1 + urls.length) % urls.length
}

function characterVideoUrls(character) {
  const raw = character?.videos?.trim()
  if (!raw) return []
  const lines = raw.split(/\r?\n/).map(l => l.trim()).filter(Boolean)
  return lines.map(line => {
    if (line.startsWith('http://') || line.startsWith('https://')) return line
    return `${API_ORIGIN}${line.startsWith('/') ? '' : '/'}${line}`
  })
}

async function saveLocation() {
  try {
    const payload = {
      name: locationForm.name,
      vibe: locationForm.vibe || null,
      aesthetic_tags: locationForm.aesthetic_tags || null,
      description: locationForm.description || null,
      color_accent: locationForm.color_accent || null,
      book_id: locationForm.book_id || null
    }
    if (locationForm.id) {
      await axios.put(`${API_BASE}/locations/${locationForm.id}`, payload)
    } else {
      await axios.post(`${API_BASE}/locations`, payload)
    }
    resetForms()
    activeForm.value = null
    await loadAll()
  } catch (e) {
    error.value = e?.message ?? tr.value.errors.saveLocation
  }
}

async function deleteLocation(id) {
  try {
    await axios.delete(`${API_BASE}/locations/${id}`)
    if (locationForm.id === id) resetForms()
    await loadAll()
  } catch (e) {
    error.value = e?.message ?? tr.value.errors.deleteLocation
  }
}

async function saveMagic() {
  try {
    const payload = {
      name: magicForm.name,
      aesthetic_tags: magicForm.aesthetic_tags || null,
      core_principles: magicForm.core_principles || null,
      limitations: magicForm.limitations || null,
      cost: magicForm.cost || null,
      color_accent: magicForm.color_accent || null,
      world_id: magicForm.world_id || null
    }
    if (magicForm.id) {
      await axios.put(`${API_BASE}/magic-systems/${magicForm.id}`, payload)
    } else {
      await axios.post(`${API_BASE}/magic-systems`, payload)
    }
    resetForms()
    activeForm.value = null
    await loadAll()
  } catch (e) {
    error.value = e?.message ?? tr.value.errors.saveMagic
  }
}

async function deleteMagic(id) {
  try {
    await axios.delete(`${API_BASE}/magic-systems/${id}`)
    if (magicForm.id === id) resetForms()
    await loadAll()
  } catch (e) {
    error.value = e?.message ?? tr.value.errors.deleteMagic
  }
}

async function saveTimeline() {
  try {
    const payload = {
      name: timelineForm.name,
      era: timelineForm.era || null,
      aesthetic_tags: timelineForm.aesthetic_tags || null,
      description: timelineForm.description || null,
      world_id: timelineForm.world_id || null
    }
    if (timelineForm.id) {
      await axios.put(`${API_BASE}/timelines/${timelineForm.id}`, payload)
    } else {
      await axios.post(`${API_BASE}/timelines`, payload)
    }
    resetForms()
    activeForm.value = null
    await loadAll()
  } catch (e) {
    error.value = e?.message ?? tr.value.errors.saveTimeline
  }
}

async function deleteTimeline(id) {
  try {
    await axios.delete(`${API_BASE}/timelines/${id}`)
    if (timelineForm.id === id) resetForms()
    await loadAll()
  } catch (e) {
    error.value = e?.message ?? tr.value.errors.deleteTimeline
  }
}

async function saveRelationship() {
  try {
    const payload = {
      label: relationshipForm.label || null,
      aesthetic_tags: relationshipForm.aesthetic_tags || null,
      intensity: relationshipForm.intensity,
      notes: relationshipForm.notes || null,
      source_character_id: relationshipForm.source_character_id,
      target_character_id: relationshipForm.target_character_id
    }
    if (relationshipForm.id) {
      await axios.put(`${API_BASE}/relationships/${relationshipForm.id}`, payload)
    } else {
      await axios.post(`${API_BASE}/relationships`, payload)
    }
    resetForms()
    activeForm.value = null
    await loadAll()
  } catch (e) {
    error.value = e?.message ?? tr.value.errors.saveRelationship
  }
}

async function deleteRelationship(id) {
  try {
    await axios.delete(`${API_BASE}/relationships/${id}`)
    if (relationshipForm.id === id) resetForms()
    await loadAll()
  } catch (e) {
    error.value = e?.message ?? tr.value.errors.deleteRelationship
  }
}

async function saveRace() {
  try {
    const payload = {
      name: raceForm.name,
      description: raceForm.description || null,
      origin: raceForm.origin || null,
      appearance: raceForm.appearance || null,
      physiology: raceForm.physiology || null,
      culture_traditions: raceForm.culture_traditions || null,
      social_structure: raceForm.social_structure || null,
      relations_with_other_races: raceForm.relations_with_other_races || null,
      home_world_id: raceForm.home_world_id || null,
      home_location_id: raceForm.home_location_id || null,
      language_id: raceForm.language_id || null,
      character_ids: raceForm.character_ids?.length ? raceForm.character_ids : []
    }
    if (raceForm.id) {
      await axios.put(`${API_BASE}/races/${raceForm.id}`, payload)
    } else {
      await axios.post(`${API_BASE}/races`, payload)
    }
    resetForms()
    activeForm.value = null
    await loadAll()
  } catch (e) {
    error.value = e?.message ?? tr.value.errors.saveRace
  }
}

async function deleteRace(id) {
  try {
    await axios.delete(`${API_BASE}/races/${id}`)
    if (raceForm.id === id) resetForms()
    await loadAll()
  } catch (e) {
    error.value = e?.message ?? tr.value.errors.deleteRace
  }
}

function editRace(race) {
  Object.assign(raceForm, {
    id: race.id,
    name: race.name || '',
    description: race.description || '',
    origin: race.origin || '',
    appearance: race.appearance || '',
    physiology: race.physiology || '',
    culture_traditions: race.culture_traditions || '',
    social_structure: race.social_structure || '',
    relations_with_other_races: race.relations_with_other_races || '',
    home_world_id: race.home_world_id ?? null,
    home_location_id: race.home_location_id ?? null,
    language_id: race.language_id ?? null,
    character_ids: race.character_ids ? [...race.character_ids] : []
  })
  activeForm.value = 'races'
}

function editWorld(world) {
  Object.assign(worldForm, {
    id: world.id,
    name: world.name,
    aesthetic: world.aesthetic || '',
    description: world.description || ''
  })
  activeForm.value = 'worlds'
}

function editBook(book) {
  Object.assign(bookForm, {
    id: book.id,
    title: book.title || '',
    title_working: book.title_working || '',
    genre: book.genre || '',
    subgenres: book.subgenres || '',
    target_audience: book.target_audience || '',
    tagline: book.tagline || '',
    mood_palette: book.mood_palette || '',
    synopsis: book.synopsis || '',
    synopsis_versions: book.synopsis_versions || '',
    summary: book.summary || '',
    status: book.status || '',
    start_date: book.start_date || '',
    deadline: book.deadline || '',
    completion_date: book.completion_date || '',
    world_id: book.world_id ?? null,
    cover: book.cover || '',
    author_notes: book.author_notes || '',
    storylines: book.storylines ? [...book.storylines] : [],
    chapters: book.chapters ? [...book.chapters] : [],
    character_ids: book.character_ids ? [...book.character_ids] : []
  })
  activeForm.value = 'books'
}

function populateCharacterForm(character) {
  const data = { id: character.id, name: character.name }
  for (const key of Object.keys(CHARACTER_EMPTY)) {
    if (key === 'id' || key === 'name' || key === 'book_ids' || key === 'goals') continue
    data[key] = character[key] || ''
  }
  data.book_ids = character.book_ids ? [...character.book_ids] : []
  data.goals = (character.goals || []).map(g => ({
    id: g.id, character_id: g.character_id, content: g.content || '', sort_order: g.sort_order ?? 0
  }))
  Object.assign(characterForm, data)
}

function editCharacter(character) {
  populateCharacterForm(character)
  router.push({ name: 'characterEdit', params: { id: character.id } })
}

function editLocation(location) {
  Object.assign(locationForm, {
    id: location.id,
    name: location.name,
    vibe: location.vibe || '',
    aesthetic_tags: location.aesthetic_tags || '',
    description: location.description || '',
    color_accent: location.color_accent || '',
    book_id: location.book_id || null
  })
  activeForm.value = 'locations'
}

function editMagic(magic) {
  Object.assign(magicForm, {
    id: magic.id,
    name: magic.name,
    aesthetic_tags: magic.aesthetic_tags || '',
    core_principles: magic.core_principles || '',
    limitations: magic.limitations || '',
    cost: magic.cost || '',
    color_accent: magic.color_accent || '',
    world_id: magic.world_id || null
  })
  activeForm.value = 'magic'
}

function editTimeline(timeline) {
  Object.assign(timelineForm, {
    id: timeline.id,
    name: timeline.name,
    era: timeline.era || '',
    aesthetic_tags: timeline.aesthetic_tags || '',
    description: timeline.description || '',
    world_id: timeline.world_id || null
  })
  activeForm.value = 'timelines'
}

function editRelationship(rel) {
  Object.assign(relationshipForm, {
    id: rel.id,
    label: rel.label || '',
    aesthetic_tags: rel.aesthetic_tags || '',
    intensity: rel.intensity ?? null,
    notes: rel.notes || '',
    source_character_id: rel.source_character_id,
    target_character_id: rel.target_character_id
  })
  activeForm.value = 'relationships'
}

const filteredWorlds = computed(() => worlds.value)

const filteredBooks = computed(() =>
  books.value.filter(b => (worldFilter.value ? b.world_id === worldFilter.value : true))
)

const filteredCharacters = computed(() =>
  characters.value.filter(c =>
    bookFilter.value == null || (c.book_ids && c.book_ids.includes(bookFilter.value))
  )
)

const filteredLocations = computed(() =>
  locations.value.filter(l => (bookFilter.value ? l.book_id === bookFilter.value : true))
)

const filteredMagic = computed(() =>
  magicSystems.value.filter(m => (worldFilter.value ? m.world_id === worldFilter.value : true))
)

const filteredTimelines = computed(() =>
  timelines.value.filter(t => (worldFilter.value ? t.world_id === worldFilter.value : true))
)

const filteredRaces = computed(() =>
  races.value.filter(r => (worldFilter.value ? r.home_world_id === worldFilter.value : true))
)

const filteredRelationships = computed(() => {
  if (!bookFilter.value) return relationships.value
  const charIds = new Set(
    characters.value
      .filter(c => c.book_ids && c.book_ids.includes(bookFilter.value))
      .map(c => c.id)
  )
  return relationships.value.filter(
    r => charIds.has(r.source_character_id) && charIds.has(r.target_character_id)
  )
})

const graphWidth = 640
const graphHeight = 360

const graphNodes = computed(() => {
  const visibleCharacters =
    bookFilter.value != null
      ? characters.value.filter(c => c.book_ids && c.book_ids.includes(bookFilter.value))
      : characters.value
  const count = visibleCharacters.length || 1
  const radius = 130
  const centerX = graphWidth / 2
  const centerY = graphHeight / 2
  return visibleCharacters.map((c, index) => {
    const angle = (index / count) * Math.PI * 2
    return {
      id: c.id,
      name: c.name,
      color: c.color_accent || '#f97316',
      x: centerX + radius * Math.cos(angle),
      y: centerY + radius * Math.sin(angle)
    }
  })
})

const graphLinks = computed(() => {
  const nodesById = new Map(graphNodes.value.map(n => [n.id, n]))
  return filteredRelationships.value
    .map(rel => {
      const source = nodesById.get(rel.source_character_id)
      const target = nodesById.get(rel.target_character_id)
      if (!source || !target) return null
      return {
        id: rel.id,
        label: rel.label,
        source,
        target,
        intensity: rel.intensity ?? 5
      }
    })
    .filter(Boolean)
})

const currentWorldId = computed(() => {
  if (route.name !== 'worldDetail') return null
  const raw = Number(route.params.id)
  return Number.isNaN(raw) ? null : raw
})

const currentWorld = computed(() => {
  if (currentWorldId.value == null) return null
  return worlds.value.find(w => w.id === currentWorldId.value) || null
})

const worldBooks = computed(() => {
  if (currentWorldId.value == null) return []
  return books.value.filter(b => b.world_id === currentWorldId.value)
})

const worldMagic = computed(() => {
  if (currentWorldId.value == null) return []
  return magicSystems.value.filter(m => m.world_id === currentWorldId.value)
})

const worldTimelines = computed(() => {
  if (currentWorldId.value == null) return []
  return timelines.value.filter(t => t.world_id === currentWorldId.value)
})

const worldCharacters = computed(() => {
  if (currentWorldId.value == null) return []
  const bookIds = new Set(worldBooks.value.map(b => b.id))
  return characters.value.filter(
    c => c.book_ids && c.book_ids.some(bid => bookIds.has(bid))
  )
})

const worldLocations = computed(() => {
  if (currentWorldId.value == null) return []
  const bookIds = new Set(worldBooks.value.map(b => b.id))
  return locations.value.filter(l => l.book_id && bookIds.has(l.book_id))
})

const currentCharacterId = computed(() => {
  if (route.name !== 'characterDetail') return null
  const raw = Number(route.params.id)
  return Number.isNaN(raw) ? null : raw
})

const currentCharacter = computed(() => {
  if (currentCharacterId.value == null) return null
  return characters.value.find(c => c.id === currentCharacterId.value) || null
})

const charBooks = computed(() => {
  if (!currentCharacter.value?.book_ids?.length) return []
  return books.value.filter(b => currentCharacter.value.book_ids.includes(b.id))
})

const charRelationships = computed(() => {
  if (currentCharacterId.value == null) return []
  return relationships.value.filter(
    r => r.source_character_id === currentCharacterId.value || r.target_character_id === currentCharacterId.value
  )
})

const charRelatedCharacters = computed(() => {
  if (currentCharacterId.value == null) return []
  const ids = new Set()
  charRelationships.value.forEach(r => {
    if (r.source_character_id !== currentCharacterId.value) ids.add(r.source_character_id)
    if (r.target_character_id !== currentCharacterId.value) ids.add(r.target_character_id)
  })
  return characters.value.filter(c => ids.has(c.id))
})

const charLocations = computed(() => {
  if (!currentCharacter.value?.book_ids?.length) return []
  const bookIds = new Set(currentCharacter.value.book_ids)
  return locations.value.filter(l => l.book_id && bookIds.has(l.book_id))
})

const charMagic = computed(() => {
  const worldIds = new Set(charBooks.value.map(b => b.world_id).filter(Boolean))
  if (!worldIds.size) return []
  return magicSystems.value.filter(m => m.world_id && worldIds.has(m.world_id))
})

const charTimelines = computed(() => {
  const worldIds = new Set(charBooks.value.map(b => b.world_id).filter(Boolean))
  if (!worldIds.size) return []
  return timelines.value.filter(t => t.world_id && worldIds.has(t.world_id))
})

const charGraphNodes = computed(() => {
  if (currentCharacterId.value == null) return []
  const involvedIds = new Set([currentCharacterId.value])
  charRelationships.value.forEach(r => {
    involvedIds.add(r.source_character_id)
    involvedIds.add(r.target_character_id)
  })
  const involved = characters.value.filter(c => involvedIds.has(c.id))
  const count = involved.length || 1
  const radius = 130
  const cX = graphWidth / 2
  const cY = graphHeight / 2
  return involved.map((c, i) => {
    const angle = (i / count) * Math.PI * 2
    return {
      id: c.id,
      name: c.name,
      color: c.color_accent || '#f97316',
      x: cX + radius * Math.cos(angle),
      y: cY + radius * Math.sin(angle),
      isCurrent: c.id === currentCharacterId.value
    }
  })
})

const charGraphLinks = computed(() => {
  const nodesById = new Map(charGraphNodes.value.map(n => [n.id, n]))
  return charRelationships.value
    .map(rel => {
      const source = nodesById.get(rel.source_character_id)
      const target = nodesById.get(rel.target_character_id)
      if (!source || !target) return null
      return { id: rel.id, label: rel.label, source, target, intensity: rel.intensity ?? 5 }
    })
    .filter(Boolean)
})

onMounted(loadAll)

watch(() => route.name, (name) => {
  if (name === 'characterNew') {
    resetForms()
  } else if (name === 'characterEdit') {
    const id = Number(route.params.id)
    const ch = characters.value.find(c => c.id === id)
    if (ch) populateCharacterForm(ch)
  }
}, { immediate: true })
</script>

<template>
  <div class="app-shell" :class="{ 'nav-collapsed': !navExpanded, 'modal-open': !!activeForm && activeForm !== 'characters' }">
    <aside class="sidebar">
      <div class="brand-row">
        <div class="brand">
          <span class="dot"></span>
          <span class="title" v-if="navExpanded">{{ tr.appTitle }}</span>
        </div>
        <button class="icon-btn nav-toggle-btn" type="button" @click="toggleNav" :title="tr.navToggleTitle">
          ☰
        </button>
      </div>
      <nav class="nav sidebar-nav">
        <button
          class="nav-item"
          :class="{ active: activeTab === 'worlds' }"
          @click="activeTab = 'worlds'"
          :title="tr.tabs.worlds"
        >
          <span class="nav-icon">🌐</span>
          <span v-if="navExpanded">{{ tr.tabs.worlds }}</span>
        </button>
        <button
          class="nav-item"
          :class="{ active: activeTab === 'books' }"
          @click="activeTab = 'books'"
          :title="tr.tabs.books"
        >
          <span class="nav-icon">📖</span>
          <span v-if="navExpanded">{{ tr.tabs.books }}</span>
        </button>
        <button
          class="nav-item"
          :class="{ active: activeTab === 'characters' }"
          @click="activeTab = 'characters'"
          :title="tr.tabs.characters"
        >
          <span class="nav-icon">👤</span>
          <span v-if="navExpanded">{{ tr.tabs.characters }}</span>
        </button>
        <button
          class="nav-item"
          :class="{ active: activeTab === 'locations' }"
          @click="activeTab = 'locations'"
          :title="tr.tabs.locations"
        >
          <span class="nav-icon">📍</span>
          <span v-if="navExpanded">{{ tr.tabs.locations }}</span>
        </button>
        <div class="nav-divider"></div>
        <button
          class="nav-item"
          :class="{ active: activeTab === 'magic' }"
          @click="activeTab = 'magic'"
          :title="tr.tabs.magic"
        >
          <span class="nav-icon">✨</span>
          <span v-if="navExpanded">{{ tr.tabs.magic }}</span>
        </button>
        <button
          class="nav-item"
          :class="{ active: activeTab === 'timelines' }"
          @click="activeTab = 'timelines'"
          :title="tr.tabs.timelines"
        >
          <span class="nav-icon">⏳</span>
          <span v-if="navExpanded">{{ tr.tabs.timelines }}</span>
        </button>
        <button
          class="nav-item"
          :class="{ active: activeTab === 'races' }"
          @click="activeTab = 'races'"
          :title="tr.tabs.races"
        >
          <span class="nav-icon">👥</span>
          <span v-if="navExpanded">{{ tr.tabs.races }}</span>
        </button>
        <button
          class="nav-item"
          :class="{ active: activeTab === 'relationships' }"
          @click="activeTab = 'relationships'"
          :title="tr.tabs.relationships"
        >
          <span class="nav-icon">🔗</span>
          <span v-if="navExpanded">{{ tr.tabs.relationships }}</span>
        </button>
      </nav>
      <div class="hint" v-if="navExpanded">
        <p class="hint-title">{{ tr.tipTitle }}</p>
        <p class="hint-body">
          {{ tr.tipBody }}
        </p>
      </div>
    </aside>

    <main class="main">
      <header class="main-header">
        <div class="header-controls">
          <div class="header-icon-row">
            <div class="create-wrapper">
              <button
                class="icon-btn"
                type="button"
                @click="toggleCreateMenu"
                :title="tr.createMenuTitle"
              >
                ＋
              </button>
              <div v-if="showCreateMenu" class="create-menu">
                <button type="button" @click="createAndGo('worlds')">
                  {{ tr.tabs.worlds }}
                </button>
                <button type="button" @click="createAndGo('books')">
                  {{ tr.tabs.books }}
                </button>
                <button type="button" @click="createAndGo('characters')">
                  {{ tr.tabs.characters }}
                </button>
                <button type="button" @click="createAndGo('locations')">
                  {{ tr.tabs.locations }}
                </button>
                <button type="button" @click="createAndGo('magic')">
                  {{ tr.tabs.magic }}
                </button>
                <button type="button" @click="createAndGo('timelines')">
                  {{ tr.tabs.timelines }}
                </button>
                <button type="button" @click="createAndGo('races')">
                  {{ tr.tabs.races }}
                </button>
                <button type="button" @click="createAndGo('relationships')">
                  {{ tr.tabs.relationships }}
                </button>
              </div>
            </div>
            <button class="lang-toggle" type="button" @click="switchLang">
              {{ tr.languageToggle }}
            </button>
          </div>
        </div>
      </header>

      <div class="page-heading">
        <div class="page-heading-row">
          <div>
            <h1 v-if="route.name === 'worldDetail' && currentWorld">
              {{ currentWorld.name }}
            </h1>
        <h1 v-else-if="route.name === 'characterNew'">New Character</h1>
        <h1 v-else-if="route.name === 'characterEdit' && currentCharacter">
          Editing: {{ currentCharacter.name }}
        </h1>
        <h1 v-else-if="route.name === 'characterDetail' && currentCharacter">
          {{ currentCharacter.name }}
        </h1>
            <h1 v-else-if="activeTab === 'worlds'">{{ tr.worlds.title }}</h1>
            <h1 v-else-if="activeTab === 'books'">{{ tr.books.title }}</h1>
            <h1 v-else-if="activeTab === 'characters'">{{ tr.characters.title }}</h1>
            <h1 v-else-if="activeTab === 'locations'">{{ tr.locations.title }}</h1>
            <h1 v-else-if="activeTab === 'magic'">{{ tr.magic.title }}</h1>
            <h1 v-else-if="activeTab === 'timelines'">{{ tr.timelines.title }}</h1>
            <h1 v-else-if="activeTab === 'races'">{{ tr.races.title }}</h1>
            <h1 v-else>{{ tr.relationships.title }}</h1>
            <p>{{ tr.headerDescription }}</p>
          </div>
          <button
            v-if="route.name !== 'worldDetail' && route.name !== 'characterDetail' && route.name !== 'characterNew' && route.name !== 'characterEdit'"
            class="btn primary page-create-btn"
            type="button"
            @click="createAndGo(activeTab)"
          >
            <span v-if="activeTab === 'worlds'">+ {{ tr.worlds.formTitleNew }}</span>
            <span v-else-if="activeTab === 'books'">+ {{ tr.books.formTitleNew }}</span>
            <span v-else-if="activeTab === 'characters'">+ {{ tr.characters.formTitleNew }}</span>
            <span v-else-if="activeTab === 'locations'">+ {{ tr.locations.formTitleNew }}</span>
            <span v-else-if="activeTab === 'magic'">+ {{ tr.magic.formTitleNew }}</span>
            <span v-else-if="activeTab === 'timelines'">+ {{ tr.timelines.formTitleNew }}</span>
            <span v-else-if="activeTab === 'races'">+ {{ tr.races.formTitleNew }}</span>
            <span v-else>+ {{ tr.relationships.formTitleNew }}</span>
          </button>
        </div>
      </div>

      <div
        class="filters"
        v-if="route.name !== 'worldDetail' && route.name !== 'characterDetail' && route.name !== 'characterNew' && route.name !== 'characterEdit' && activeTab !== 'worlds' && activeTab !== 'relationships'"
      >
        <label v-if="activeTab !== 'worlds'">
          <span>{{ tr.worldFilter }}</span>
          <select v-model.number="worldFilter">
            <option :value="null">{{ tr.allWorlds }}</option>
            <option v-for="world in worlds" :key="world.id" :value="world.id">
              {{ world.name }}
            </option>
          </select>
        </label>
        <label v-if="activeTab !== 'books'">
          <span>{{ tr.bookFilter }}</span>
          <select v-model.number="bookFilter">
            <option :value="null">{{ tr.allBooks }}</option>
            <option v-for="book in books" :key="book.id" :value="book.id">
              {{ book.title }}
            </option>
          </select>
        </label>
      </div>

      <section v-if="error" class="banner banner-error">
        {{ error }}
      </section>

      <section v-if="loading" class="banner banner-soft">
        {{ tr.loading }}
      </section>

      <section v-if="route.name === 'worldDetail'" class="world-detail">
        <div v-if="!currentWorld" class="banner banner-error">
          {{ tr.errors.load }}
        </div>
        <div v-else class="world-detail-layout">
          <section class="card world-summary">
            <header>
              <div>
                <h2>{{ currentWorld.name }}</h2>
                <p class="meta">{{ currentWorld.aesthetic }}</p>
              </div>
              <button class="btn ghost" type="button" @click="editWorld(currentWorld)">
                {{ tr.worlds.formTitleEdit }}
              </button>
            </header>
            <p class="body">{{ currentWorld.description }}</p>
          </section>

          <section class="card">
            <header>
              <h2>{{ tr.books.title }}</h2>
            </header>
            <p class="meta" v-if="!worldBooks.length">{{ tr.allBooks }}</p>
            <ul v-else class="detail-list">
              <li v-for="book in worldBooks" :key="book.id">
                <strong>{{ book.title }}</strong>
                <span class="meta">{{ book.tagline }}</span>
              </li>
            </ul>
          </section>

          <section class="card">
            <header>
              <h2>{{ tr.characters.title }}</h2>
            </header>
            <p class="meta" v-if="!worldCharacters.length">{{ tr.characters.unattached }}</p>
            <ul v-else class="detail-list">
              <li v-for="ch in worldCharacters" :key="ch.id">
                <strong>{{ ch.name }}</strong>
                <span class="meta">{{ ch.role }}</span>
              </li>
            </ul>
          </section>

          <section class="card">
            <header>
              <h2>{{ tr.locations.title }}</h2>
            </header>
            <p class="meta" v-if="!worldLocations.length">{{ tr.locations.unattached }}</p>
            <ul v-else class="detail-list">
              <li v-for="loc in worldLocations" :key="loc.id">
                <strong>{{ loc.name }}</strong>
                <span class="meta">{{ loc.vibe }}</span>
              </li>
            </ul>
          </section>

          <section class="card">
            <header>
              <h2>{{ tr.magic.title }}</h2>
            </header>
            <p class="meta" v-if="!worldMagic.length">{{ tr.magic.unattached }}</p>
            <ul v-else class="detail-list">
              <li v-for="ms in worldMagic" :key="ms.id">
                <strong>{{ ms.name }}</strong>
                <span class="meta">{{ ms.cost }}</span>
              </li>
            </ul>
          </section>

          <section class="card">
            <header>
              <h2>{{ tr.timelines.title }}</h2>
            </header>
            <p class="meta" v-if="!worldTimelines.length">{{ tr.timelines.unattached }}</p>
            <ul v-else class="detail-list">
              <li v-for="tl in worldTimelines" :key="tl.id">
                <strong>{{ tl.name }}</strong>
                <span class="meta">{{ tl.era }}</span>
              </li>
            </ul>
          </section>
        </div>
      </section>

      <section v-else-if="route.name === 'characterNew' || route.name === 'characterEdit'" class="char-form-page">
        <form @submit.prevent="saveCharacter" class="char-form-grid">

          <div class="cfp-col cfp-col-left">
            <div class="card cfp-section">
              <h3 class="form-section-title">Identity</h3>
              <div class="form-grid">
                <label><span>Name *</span><input v-model="characterForm.name" required /></label>
                <label><span>First name</span><input v-model="characterForm.first_name" /></label>
              </div>
              <div class="form-grid">
                <label><span>Nickname</span><input v-model="characterForm.nickname" /></label>
                <label><span>Full name</span><input v-model="characterForm.full_name" /></label>
              </div>
              <div class="form-grid">
                <label><span>Gender</span><input v-model="characterForm.gender" /></label>
                <label><span>Pronouns</span><input v-model="characterForm.pronouns" /></label>
              </div>
              <label class="form-full"><span>Abbreviations</span><input v-model="characterForm.abbreviations" /></label>
              <label class="form-full"><span>Who calls them that?</span><textarea v-model="characterForm.abbreviations_note" rows="2" /></label>
              <label class="form-full"><span>Name explanation</span><textarea v-model="characterForm.name_explanation" rows="2" /></label>
            </div>

            <div class="card cfp-section">
              <h3 class="form-section-title">Age & Origin</h3>
              <div class="form-grid">
                <label><span>Age</span><input v-model="characterForm.age" /></label>
                <label>
                  <span>Age category</span>
                  <select v-model="characterForm.age_category">
                    <option value="">—</option>
                    <option value="child">Child</option>
                    <option value="teenager">Teenager</option>
                    <option value="adult">Adult</option>
                    <option value="elderly">Elderly</option>
                    <option value="immortal">Immortal</option>
                  </select>
                </label>
              </div>
              <div class="form-grid">
                <label><span>Date of birth</span><input v-model="characterForm.date_of_birth" /></label>
                <label><span>Zodiac sign</span><input v-model="characterForm.zodiac_sign" /></label>
              </div>
              <label class="form-full"><span>Epoch (link to timeline)</span><input v-model="characterForm.epoch" /></label>
            </div>

            <div class="card cfp-section">
              <h3 class="form-section-title">Type & Appearance</h3>
              <div class="form-grid">
                <label><span>Type / Race</span><input v-model="characterForm.type_race" /></label>
                <label><span>Species</span><input v-model="characterForm.species" /></label>
              </div>
              <div class="form-grid">
                <label><span>Role</span><input v-model="characterForm.role" /></label>
                <label>
                  <span>Status</span>
                  <select v-model="characterForm.status">
                    <option value="">—</option>
                    <option value="alive">Alive</option>
                    <option value="dead">Dead</option>
                    <option value="missing">Missing</option>
                    <option value="off-stage">Off-stage</option>
                    <option value="in reserve">In reserve</option>
                  </select>
                </label>
              </div>
              <label class="form-full"><span>Aesthetic tags</span><input v-model="characterForm.aesthetic_tags" /></label>
              <label class="form-full"><span>Accent color</span><input v-model="characterForm.color_accent" type="text" placeholder="#hex or name" /></label>
              <label class="form-full">
                <span>Pictures</span>
                <div class="form-row-with-action">
                  <textarea v-model="characterForm.pictures" rows="2" placeholder="One URL per line" />
                  <input ref="charPicsInput" type="file" accept="image/*" class="hidden-file-input" @change="uploadCharacterImage" />
                  <button type="button" class="btn ghost" @click="triggerCharPicsUpload">Upload</button>
                </div>
              </label>
              <label class="form-full">
                <span>Videos</span>
                <div class="form-row-with-action">
                  <textarea v-model="characterForm.videos" rows="2" placeholder="One mp4 / webm URL per line" />
                  <input
                    ref="charVideosInput"
                    type="file"
                    accept="video/mp4,video/webm"
                    class="hidden-file-input"
                    @change="uploadCharacterVideo"
                  />
                  <button type="button" class="btn ghost" @click="triggerCharVideosUpload">Upload</button>
                </div>
              </label>
              <label class="form-full"><span>Appearance</span><textarea v-model="characterForm.appearance" rows="4" placeholder="Height, build, eye color, hair, distinguishing features…" /></label>
            </div>

            <div class="card cfp-section">
              <h3 class="form-section-title">Biography & Background</h3>
              <label class="form-full"><span>Biography</span><textarea v-model="characterForm.biography" rows="4" /></label>
              <label class="form-full"><span>Geography</span><textarea v-model="characterForm.geography" rows="3" placeholder="Where they lived, live, have been…" /></label>
              <label class="form-full"><span>Occupation / Profession</span><textarea v-model="characterForm.occupation" rows="2" /></label>
              <label class="form-full"><span>Skills</span><textarea v-model="characterForm.skills" rows="2" /></label>
              <label class="form-full"><span>Magical abilities</span><textarea v-model="characterForm.magical_abilities" rows="2" /></label>
            </div>
          </div>

          <div class="cfp-col cfp-col-right">
            <div class="card cfp-section">
              <h3 class="form-section-title">Personality</h3>
              <label class="form-full"><span>Character traits</span><textarea v-model="characterForm.character_traits" rows="4" placeholder="Tags + descriptions of each trait…" /></label>
              <label class="form-full"><span>Strengths</span><textarea v-model="characterForm.strengths" rows="3" /></label>
              <label class="form-full"><span>Weaknesses</span><textarea v-model="characterForm.weaknesses" rows="3" /></label>
              <label class="form-full"><span>Fears / Phobias</span><textarea v-model="characterForm.fears_phobias" rows="3" /></label>
              <label class="form-full"><span>Beliefs / Principles</span><textarea v-model="characterForm.beliefs_principles" rows="3" /></label>
              <label class="form-full"><span>Habits / Gestures / Behavior</span><textarea v-model="characterForm.habits_gestures" rows="3" /></label>
              <label class="form-full"><span>Interests / Hobbies</span><textarea v-model="characterForm.interests_hobbies" rows="2" /></label>
              <label class="form-full"><span>Character description (single field)</span><textarea v-model="characterForm.general_description" rows="4" /></label>
            </div>

            <div class="card cfp-section">
              <h3 class="form-section-title">Character Arc</h3>
              <label class="form-full"><span>Character arc overview</span><textarea v-model="characterForm.character_arc" rows="3" placeholder="How do they change from beginning to end?" /></label>
              <label class="form-full"><span>Starting point</span><textarea v-model="characterForm.starting_point" rows="2" placeholder="What are they like in the beginning?" /></label>
              <label class="form-full"><span>End point</span><textarea v-model="characterForm.end_point" rows="2" placeholder="How do they become?" /></label>
              <label class="form-full"><span>Key turns of the arc</span><textarea v-model="characterForm.key_arc_turns" rows="3" /></label>
            </div>

            <div class="card cfp-section">
              <h3 class="form-section-title">Goals & Motives</h3>
              <div class="goals-list">
                <div v-for="(goal, index) in characterForm.goals" :key="goal.id || `new-${index}`" class="goal-item">
                  <textarea v-model="goal.content" rows="2" placeholder="Describe a goal or motive…" />
                  <button type="button" class="icon-btn" @click="removeCharacterGoal(index)">✕</button>
                </div>
              </div>
              <button type="button" class="btn ghost" @click="addCharacterGoal">+ Add goal</button>
            </div>

            <div class="card cfp-section">
              <h3 class="form-section-title">Connections</h3>
              <label class="form-full">
                <span>Related characters</span>
                <div class="cfp-char-picker">
                  <div
                    v-for="ch in characters.filter(c => c.id !== characterForm.id)"
                    :key="ch.id"
                    class="cfp-char-chip"
                    :class="{ 'cfp-char-chip-active': (characterForm.related_characters || '').includes(ch.name) }"
                    @click="
                      characterForm.related_characters =
                        (characterForm.related_characters || '').includes(ch.name)
                          ? characterForm.related_characters.replace(ch.name, '').replace(/\n{2,}/g, '\n').trim()
                          : ((characterForm.related_characters || '') + '\n' + ch.name).trim()
                    "
                  >
                    <div class="avatar cfp-chip-avatar" :style="{ '--accent': ch.color_accent || '#f97316' }"></div>
                    <span>{{ ch.name }}</span>
                  </div>
                </div>
                <textarea v-model="characterForm.related_characters" rows="3" placeholder="Describe relationships and connections…" />
              </label>
              <label class="form-full"><span>Key events</span><textarea v-model="characterForm.key_events" rows="3" /></label>
              <label class="form-full"><span>Scenes</span><textarea v-model="characterForm.scenes" rows="2" /></label>
              <label class="form-full"><span>Magic / Spells</span><textarea v-model="characterForm.magic_notes" rows="2" /></label>
              <label class="form-full"><span>Spells</span><textarea v-model="characterForm.spells" rows="2" /></label>
              <label class="form-full"><span>Items</span><textarea v-model="characterForm.items" rows="2" /></label>
              <label class="form-full">
                <span>Books</span>
                <select v-model="characterForm.book_ids" multiple class="multi-select">
                  <option v-for="book in books" :key="book.id" :value="book.id">{{ book.title }}</option>
                </select>
              </label>
            </div>

          </div>

          <div class="card cfp-section cfp-full-width">
            <h3 class="form-section-title">Author's Notes</h3>
            <label class="form-full"><span>Notes</span><textarea v-model="characterForm.author_notes" rows="6" /></label>
            <label class="form-full"><span>Note tags</span><input v-model="characterForm.author_notes_tags" placeholder="Tags for sorting notes…" /></label>
          </div>

          <div class="cfp-footer">
            <button type="button" class="btn ghost" @click="router.push('/characters')">Cancel</button>
            <button type="submit" class="btn primary">
              {{ characterForm.id ? 'Save changes' : 'Create character' }}
            </button>
          </div>
        </form>
      </section>

      <section v-else-if="route.name === 'characterDetail'" class="character-profile">
        <div v-if="!currentCharacter" class="banner banner-error">
          {{ tr.errors.load }}
        </div>
        <div v-else class="character-profile-layout">

          <div class="cp-hero-col">
            <div
              class="cp-hero"
              :style="{ '--accent': currentCharacter.color_accent || '#A855F7' }"
            >
              <img
                v-if="currentCharacterPhotoUrl"
                :src="currentCharacterPhotoUrl"
                :alt="currentCharacter.name"
                class="cp-hero-img"
                @error="($event.target).classList.add('pic-failed')"
              />
              <button
                v-if="characterPictureUrls(currentCharacter).length > 1"
                class="cp-hero-arrow cp-hero-arrow-left"
                type="button"
                @click="prevCurrentCharacterPhoto"
              >
                ‹
              </button>
              <button
                v-if="characterPictureUrls(currentCharacter).length > 1"
                class="cp-hero-arrow cp-hero-arrow-right"
                type="button"
                @click="nextCurrentCharacterPhoto"
              >
                ›
              </button>
            </div>

            <div v-if="characterPictureUrls(currentCharacter).length > 1" class="cp-photo-dots">
              <button
                v-for="(url, idx) in characterPictureUrls(currentCharacter)"
                :key="url"
                type="button"
                class="cp-photo-dot"
                :class="{ 'cp-photo-dot-active': idx === currentCharacterPhotoIndex }"
                @click="currentCharacterPhotoIndex = idx"
              />
            </div>

            <div v-if="characterVideoUrls(currentCharacter).length" class="cp-video-list">
              <video
                v-for="url in characterVideoUrls(currentCharacter)"
                :key="url"
                class="cp-video"
                :src="url"
                controls
              />
            </div>

            <div class="cp-actions">
              <button class="btn primary" type="button" @click="editCharacter(currentCharacter)">
                {{ tr.characters.formTitleEdit }}
              </button>
              <button class="btn ghost" type="button" @click="deleteCharacter(currentCharacter.id); router.push('/characters')">
                {{ tr.worlds.clear || 'Delete' }}
              </button>
            </div>

            <div v-if="currentCharacter.aesthetic_tags" class="cp-tags">
              <span
                v-for="tag in currentCharacter.aesthetic_tags.split(',').map(t => t.trim()).filter(Boolean)"
                :key="tag"
                class="chip"
              >{{ tag }}</span>
            </div>
          </div>

          <div class="cp-info-col">

            <section class="cp-identity card">
              <h3>{{ currentCharacter.name }}</h3>
              <p v-if="currentCharacter.role" class="cp-role">{{ currentCharacter.role }}</p>
              <div class="cp-chips">
                <span v-if="currentCharacter.species" class="chip">{{ currentCharacter.species }}</span>
                <span v-if="currentCharacter.age" class="chip">{{ currentCharacter.age }}</span>
                <span v-if="currentCharacter.pronouns" class="chip">{{ currentCharacter.pronouns }}</span>
                <span v-if="currentCharacter.status" class="chip chip-status">{{ currentCharacter.status }}</span>
              </div>
              <div class="cp-names" v-if="currentCharacter.first_name || currentCharacter.nickname || currentCharacter.full_name || currentCharacter.abbreviations">
                <p v-if="currentCharacter.first_name"><span class="cp-label">First name</span> {{ currentCharacter.first_name }}</p>
                <p v-if="currentCharacter.nickname"><span class="cp-label">Nickname</span> {{ currentCharacter.nickname }}</p>
                <p v-if="currentCharacter.full_name"><span class="cp-label">Full name</span> {{ currentCharacter.full_name }}</p>
                <p v-if="currentCharacter.abbreviations"><span class="cp-label">Abbreviations</span> {{ currentCharacter.abbreviations }}</p>
              </div>
              <p v-if="currentCharacter.name_explanation" class="cp-text-muted">{{ currentCharacter.name_explanation }}</p>
            </section>

            <section v-if="currentCharacter.physical_description" class="card">
              <h3>Physical Description</h3>
              <p class="cp-text">{{ currentCharacter.physical_description }}</p>
            </section>

            <section v-if="currentCharacter.personality" class="card">
              <h3>Personality</h3>
              <p class="cp-text">{{ currentCharacter.personality }}</p>
            </section>

            <section v-if="currentCharacter.biography" class="card">
              <h3>Biography</h3>
              <p class="cp-text">{{ currentCharacter.biography }}</p>
            </section>

            <section v-if="currentCharacter.geography" class="card">
              <h3>Geography</h3>
              <p class="cp-text">{{ currentCharacter.geography }}</p>
            </section>

            <section v-if="currentCharacter.occupation || currentCharacter.skills" class="card">
              <h3>Occupation & Skills</h3>
              <p v-if="currentCharacter.occupation" class="cp-text">{{ currentCharacter.occupation }}</p>
              <p v-if="currentCharacter.skills" class="cp-text">{{ currentCharacter.skills }}</p>
            </section>

            <section v-if="currentCharacter.goals && currentCharacter.goals.length" class="card">
              <h3>Goals & Motives</h3>
              <ul class="cp-goals">
                <li v-for="goal in currentCharacter.goals" :key="goal.id">
                  {{ goal.content }}
                </li>
              </ul>
            </section>

            <section v-if="currentCharacter.magical_abilities" class="card">
              <h3>Magical Abilities</h3>
              <p class="cp-text">{{ currentCharacter.magical_abilities }}</p>
            </section>

            <section v-if="currentCharacter.general_description" class="card">
              <h3>Character Description</h3>
              <p class="cp-text">{{ currentCharacter.general_description }}</p>
            </section>

            <section v-if="currentCharacter.key_events" class="card">
              <h3>Key Events</h3>
              <p class="cp-text">{{ currentCharacter.key_events }}</p>
            </section>

            <section v-if="currentCharacter.author_notes" class="card">
              <h3>Author's Notes</h3>
              <p class="cp-text">{{ currentCharacter.author_notes }}</p>
              <p v-if="currentCharacter.author_notes_tags" class="tags">{{ currentCharacter.author_notes_tags }}</p>
            </section>

          </div>

          <div class="cp-sidebar-col">

            <section class="card" v-if="charBooks.length">
              <h3>Books</h3>
              <ul class="detail-list">
                <li v-for="book in charBooks" :key="book.id">
                  <strong>{{ book.title }}</strong>
                  <span class="meta">{{ book.tagline }}</span>
                </li>
              </ul>
            </section>

            <section class="card" v-if="charRelationships.length">
              <h3>Relationships</h3>
              <svg
                :width="graphWidth"
                :height="graphHeight"
                viewBox="0 0 640 360"
                class="graph-svg"
              >
                <defs>
                  <marker id="cp-arrow" markerWidth="8" markerHeight="8" refX="16" refY="4" orient="auto">
                    <path d="M0,0 L8,4 L0,8 Z" fill="rgba(148,163,184,0.6)" />
                  </marker>
                </defs>
                <g>
                  <line
                    v-for="link in charGraphLinks"
                    :key="link.id"
                    :x1="link.source.x"
                    :y1="link.source.y"
                    :x2="link.target.x"
                    :y2="link.target.y"
                    :stroke="link.source.color"
                    :stroke-width="1 + link.intensity * 0.3"
                    stroke-opacity="0.6"
                    marker-end="url(#cp-arrow)"
                  />
                </g>
                <g>
                  <g v-for="node in charGraphNodes" :key="node.id">
                    <circle
                      :cx="node.x"
                      :cy="node.y"
                      :r="node.isCurrent ? 12 : 8"
                      :fill="node.color"
                      :stroke="node.isCurrent ? '#f1f5f9' : 'none'"
                      :stroke-width="node.isCurrent ? 2 : 0"
                      opacity="0.85"
                    />
                    <text
                      :x="node.x"
                      :y="node.y + (node.isCurrent ? 22 : 18)"
                      text-anchor="middle"
                      class="graph-label"
                      :font-weight="node.isCurrent ? '700' : '400'"
                    >{{ node.name }}</text>
                  </g>
                </g>
              </svg>
              <ul class="detail-list">
                <li v-for="rel in charRelationships" :key="rel.id">
                  <strong>
                    {{ rel.source_character_id === currentCharacterId
                      ? (characters.find(c => c.id === rel.target_character_id) || {}).name
                      : (characters.find(c => c.id === rel.source_character_id) || {}).name }}
                  </strong>
                  <span class="meta">{{ rel.label }}</span>
                  <span class="small-chip">{{ rel.intensity }}/10</span>
                </li>
              </ul>
            </section>

            <section class="card" v-if="charRelatedCharacters.length">
              <h3>Related Characters</h3>
              <ul class="detail-list">
                <li
                  v-for="rc in charRelatedCharacters"
                  :key="rc.id"
                  class="cp-related-char"
                  @click="router.push({ name: 'characterDetail', params: { id: rc.id } })"
                >
                  <div class="avatar" :style="{ '--accent': rc.color_accent || '#f97316' }"></div>
                  <div>
                    <strong>{{ rc.name }}</strong>
                    <span v-if="rc.role" class="meta">{{ rc.role }}</span>
                  </div>
                </li>
              </ul>
            </section>

            <section class="card" v-if="charLocations.length">
              <h3>{{ tr.locations.title }}</h3>
              <ul class="detail-list">
                <li v-for="loc in charLocations" :key="loc.id">
                  <strong>{{ loc.name }}</strong>
                  <span class="meta">{{ loc.vibe }}</span>
                </li>
              </ul>
            </section>

            <section class="card" v-if="charMagic.length">
              <h3>{{ tr.magic.title }}</h3>
              <ul class="detail-list">
                <li v-for="ms in charMagic" :key="ms.id">
                  <strong>{{ ms.name }}</strong>
                  <span class="meta">{{ ms.cost }}</span>
                </li>
              </ul>
            </section>

            <section class="card" v-if="charTimelines.length">
              <h3>{{ tr.timelines.title }}</h3>
              <ul class="detail-list">
                <li v-for="tl in charTimelines" :key="tl.id">
                  <strong>{{ tl.name }}</strong>
                  <span class="meta">{{ tl.era }}</span>
                </li>
              </ul>
            </section>

          </div>
        </div>
      </section>

      <section v-else-if="activeTab === 'worlds'" class="grid">
        <article v-for="world in filteredWorlds" :key="world.id" class="card card-world">
          <header class="card-header-row">
            <div @click="router.push({ name: 'worldDetail', params: { id: world.id } })" class="card-clickable">
              <h2>{{ world.name }}</h2>
              <p class="pill">{{ tr.worlds.pill }}</p>
            </div>
            <button class="icon-btn" type="button" @click="deleteWorld(world.id)">✕</button>
          </header>
          <p class="meta">{{ world.aesthetic }}</p>
          <p class="body">{{ world.description }}</p>
        </article>
      </section>

      <section v-else-if="activeTab === 'books'" class="grid">
        <article v-for="book in filteredBooks" :key="book.id" class="card card-book">
          <div v-if="book.cover" class="card-book-cover" @click="editBook(book)">
            <img :src="book.cover" :alt="book.title" @error="($event.target).classList.add('pic-failed')" />
          </div>
          <header class="card-header-row">
            <div @click="editBook(book)" class="card-clickable">
              <h2>{{ book.title }}</h2>
              <p class="pill">{{ tr.books.pill }}</p>
              <span v-if="book.title_working" class="card-book-working">{{ book.title_working }}</span>
              <span v-if="book.status" class="pill pill-status">{{ book.status }}</span>
            </div>
            <button class="icon-btn" type="button" @click="deleteBook(book.id)">✕</button>
          </header>
          <p v-if="book.tagline" class="meta">{{ book.tagline }}</p>
          <p v-if="book.genre || book.target_audience" class="tags">
            <span v-if="book.genre">{{ book.genre }}</span>
            <span v-if="book.genre && book.target_audience"> · </span>
            <span v-if="book.target_audience">{{ book.target_audience }}</span>
          </p>
          <p v-if="book.summary" class="body">{{ book.summary }}</p>
          <p v-if="book.mood_palette" class="tags">{{ tr.books.palettePrefix }}{{ book.mood_palette }}</p>
        </article>
      </section>

      <section v-else-if="activeTab === 'characters'" class="character-grid">
        <article
          v-for="character in filteredCharacters"
          :key="character.id"
          class="character-card"
          @click="router.push({ name: 'characterDetail', params: { id: character.id } })"
        >
          <div class="character-card-hero" :style="{ '--accent': character.color_accent || '#A855F7' }">
            <img
              v-if="currentCardPhotoUrl(character)"
              :src="currentCardPhotoUrl(character)"
              :alt="character.name"
              class="character-card-hero-img"
              @error="($event.target).classList.add('pic-failed')"
            />
            <button
              v-if="characterPictureUrls(character).length > 1"
              class="card-hero-arrow card-hero-arrow-left"
              type="button"
              @click.stop="prevCardPhoto(character)"
            >
              ‹
            </button>
            <button
              v-if="characterPictureUrls(character).length > 1"
              class="card-hero-arrow card-hero-arrow-right"
              type="button"
              @click.stop="nextCardPhoto(character)"
            >
              ›
            </button>
          </div>
          <div class="character-card-body">
            <h2 class="character-card-name">{{ character.name }}</h2>
            <p v-if="character.role" class="character-card-role">{{ character.role }}</p>
            <div class="character-card-chips">
              <span v-if="character.species" class="chip">{{ character.species }}</span>
              <span v-if="character.age" class="chip">{{ character.age }}</span>
              <span v-if="character.status" class="chip chip-status">{{ character.status }}</span>
            </div>
            <p v-if="character.occupation" class="character-card-occupation">{{ character.occupation }}</p>
            <p
              v-if="character.personality || character.general_description"
              class="character-card-desc"
            >{{ character.personality || character.general_description }}</p>
            <p v-if="character.aesthetic_tags" class="tags">{{ character.aesthetic_tags }}</p>
            <p v-if="character.book_ids && character.book_ids.length" class="character-card-books">
              {{ books.filter(b => character.book_ids && character.book_ids.includes(b.id)).map(b => b.title).join(' · ') }}
            </p>
          </div>
        </article>
      </section>

      <section v-else-if="activeTab === 'locations'" class="grid">
        <article v-for="location in filteredLocations" :key="location.id" class="card card-location">
          <header class="card-header-row">
            <div @click="editLocation(location)" class="card-clickable row">
            <div class="swatch" :style="{ '--accent': location.color_accent || '#22C55E' }"></div>
            <div>
              <h2>{{ location.name }}</h2>
              <p class="meta">{{ location.vibe }}</p>
            </div>
            </div>
            <button class="icon-btn" type="button" @click="deleteLocation(location.id)">✕</button>
          </header>
          <p class="body">{{ location.description }}</p>
          <p class="tags">{{ location.aesthetic_tags }}</p>
        </article>
      </section>

      <section v-else-if="activeTab === 'magic'" class="grid">
        <article v-for="magic in filteredMagic" :key="magic.id" class="card card-magic">
          <header class="card-header-row">
            <div @click="editMagic(magic)" class="card-clickable row">
            <div class="swatch" :style="{ '--accent': magic.color_accent || '#38BDF8' }"></div>
            <div>
              <h2>{{ magic.name }}</h2>
              <p class="meta">{{ magic.cost }}</p>
            </div>
            </div>
            <button class="icon-btn" type="button" @click="deleteMagic(magic.id)">✕</button>
          </header>
          <p class="tags">{{ magic.aesthetic_tags }}</p>
          <p class="body">{{ magic.core_principles }}</p>
          <p class="body subtle">{{ magic.limitations }}</p>
        </article>
      </section>

      <section v-else-if="activeTab === 'timelines'" class="grid">
        <article v-for="timeline in filteredTimelines" :key="timeline.id" class="card card-timeline">
          <header class="card-header-row">
            <div @click="editTimeline(timeline)" class="card-clickable">
            <h2>{{ timeline.name }}</h2>
            <p class="pill">{{ tr.timelines.pill }}</p>
            </div>
            <button class="icon-btn" type="button" @click="deleteTimeline(timeline.id)">✕</button>
          </header>
          <p class="meta">{{ timeline.era }}</p>
          <p class="tags">{{ timeline.aesthetic_tags }}</p>
          <p class="body">{{ timeline.description }}</p>
        </article>
      </section>

      <section v-else-if="activeTab === 'races'" class="grid">
        <article v-for="race in filteredRaces" :key="race.id" class="card card-race">
          <header class="card-header-row">
            <div @click="editRace(race)" class="card-clickable">
              <h2>{{ race.name }}</h2>
              <p class="pill">{{ tr.races.pill }}</p>
            </div>
            <button class="icon-btn" type="button" @click="deleteRace(race.id)">✕</button>
          </header>
          <p v-if="race.origin" class="meta">{{ race.origin }}</p>
          <p v-if="race.description" class="body">{{ race.description }}</p>
          <p v-if="race.home_world_id" class="tags">
            {{ (worlds.find(w => w.id === race.home_world_id) || {}).name || '' }}
          </p>
        </article>
      </section>

      <section v-else-if="activeTab === 'relationships'" class="relationship-layout">
        <section class="relationship-graph card">
          <header>
            <h2>{{ tr.relationships.graphTitle }}</h2>
            <p class="meta">
              {{ tr.relationships.graphSubtitle }}
            </p>
          </header>
          <svg
            :width="graphWidth"
            :height="graphHeight"
            viewBox="0 0 640 360"
            class="graph-svg"
          >
            <defs>
              <marker
                id="arrow"
                markerWidth="6"
                markerHeight="6"
                refX="5"
                refY="3"
                orient="auto"
                markerUnits="strokeWidth"
              >
                <path d="M0,0 L0,6 L6,3 z" fill="#f97316" />
              </marker>
            </defs>
            <g>
              <line
                v-for="link in graphLinks"
                :key="link.id"
                :x1="link.source.x"
                :y1="link.source.y"
                :x2="link.target.x"
                :y2="link.target.y"
                :stroke-width="1 + (link.intensity || 1) * 0.4"
                stroke="#f97316"
                stroke-linecap="round"
                marker-end="url(#arrow)"
                opacity="0.6"
              />
            </g>
            <g>
              <g v-for="node in graphNodes" :key="node.id">
                <circle
                  :cx="node.x"
                  :cy="node.y"
                  r="18"
                  :fill="node.color"
                  stroke="#020617"
                  stroke-width="2"
                />
                <text
                  :x="node.x"
                  :y="node.y + 32"
                  text-anchor="middle"
                  class="graph-label"
                >
                  {{ node.name }}
                </text>
              </g>
            </g>
          </svg>
        </section>
        <section class="relationship-list card">
          <header>
            <h2>{{ tr.relationships.listTitle }}</h2>
            <p class="meta">{{ tr.relationships.listSubtitle }}</p>
          </header>
          <ul class="relationship-items">
            <li v-for="rel in filteredRelationships" :key="rel.id" @click="editRelationship(rel)">
              <div>
                <p class="body">
                  {{ rel.label || tr.relationships.unnamed }}
                  <span v-if="rel.intensity" class="small-chip">
                    {{ rel.intensity }}/10
                  </span>
                </p>
                <p class="tags">{{ rel.aesthetic_tags }}</p>
              </div>
              <button class="icon-btn" type="button" @click.stop="deleteRelationship(rel.id)">
                ✕
              </button>
            </li>
          </ul>
        </section>
      </section>

      <div v-if="activeForm && activeForm !== 'characters'" class="modal-backdrop" @click.self="closeForm"></div>
      <div v-if="activeForm && activeForm !== 'characters'" class="modal-form-wrapper">
        <form v-if="activeForm === 'worlds'" class="card card-form" @submit.prevent="saveWorld">
          <header class="form-header">
            <div>
              <h2 class="form-title">{{ worldForm.id ? tr.worlds.formTitleEdit : tr.worlds.formTitleNew }}</h2>
              <p class="form-subtitle">{{ tr.worlds.formSubtitle }}</p>
            </div>
            <button type="button" class="modal-close-btn" @click="closeForm">✕</button>
          </header>
          <div class="form-grid">
            <label>
              <span>{{ tr.worlds.name }}</span>
              <input v-model="worldForm.name" required />
            </label>
            <label>
              <span>{{ tr.worlds.aesthetic }}</span>
              <input v-model="worldForm.aesthetic" :placeholder="tr.worlds.aestheticPlaceholder" />
            </label>
          </div>
          <label class="form-full">
            <span>{{ tr.worlds.description }}</span>
            <textarea
              v-model="worldForm.description"
              rows="3"
              :placeholder="tr.worlds.descriptionPlaceholder"
            />
          </label>
          <div class="form-footer">
            <button type="button" class="btn ghost" @click="closeForm">{{ tr.worlds.clear }}</button>
            <button type="submit" class="btn primary">
              {{ worldForm.id ? tr.worlds.save : tr.worlds.add }}
            </button>
          </div>
        </form>
        <form v-if="activeForm === 'books'" class="card card-form card-form-wide" @submit.prevent="saveBook">
          <header class="form-header">
            <div>
              <h2 class="form-title">{{ bookForm.id ? tr.books.formTitleEdit : tr.books.formTitleNew }}</h2>
              <p class="form-subtitle">{{ tr.books.formSubtitle }}</p>
            </div>
            <button type="button" class="modal-close-btn" @click="closeForm">✕</button>
          </header>
          <div class="form-grid">
            <label>
              <span>{{ tr.books.titleLabel }}</span>
              <input v-model="bookForm.title" required />
            </label>
            <label>
              <span>{{ tr.books.titleWorking }}</span>
              <input v-model="bookForm.title_working" />
            </label>
          </div>
          <div class="form-grid">
            <label>
              <span>{{ tr.books.genre }}</span>
              <input v-model="bookForm.genre" placeholder="e.g. Fantasy, Romance" />
            </label>
            <label>
              <span>{{ tr.books.subgenres }}</span>
              <input v-model="bookForm.subgenres" placeholder="Tags or list" />
            </label>
            <label>
              <span>{{ tr.books.targetAudience }}</span>
              <input v-model="bookForm.target_audience" placeholder="YA, adult, children…" />
            </label>
          </div>
          <label class="form-full">
            <span>{{ tr.books.tagline }}</span>
            <input v-model="bookForm.tagline" :placeholder="tr.books.taglinePlaceholder" />
          </label>
          <label class="form-full">
            <span>{{ tr.books.moodPalette }}</span>
            <input v-model="bookForm.mood_palette" :placeholder="tr.books.moodPlaceholder" />
          </label>
          <div class="form-grid">
            <label>
              <span>{{ tr.books.status }}</span>
              <select v-model="bookForm.status">
                <option value="">—</option>
                <option value="draft">Draft</option>
                <option value="editing">Editing</option>
                <option value="completed">Completed</option>
                <option value="on pause">On pause</option>
              </select>
            </label>
            <label>
              <span>{{ tr.books.world }}</span>
              <select v-model.number="bookForm.world_id">
                <option :value="null">{{ tr.books.unattached }}</option>
                <option v-for="world in worlds" :key="world.id" :value="world.id">
                  {{ world.name }}
                </option>
              </select>
            </label>
            <label>
              <span>{{ tr.books.startDate }}</span>
              <input v-model="bookForm.start_date" type="text" />
            </label>
            <label>
              <span>{{ tr.books.deadline }}</span>
              <input v-model="bookForm.deadline" type="text" />
            </label>
            <label>
              <span>{{ tr.books.completionDate }}</span>
              <input v-model="bookForm.completion_date" type="text" />
            </label>
          </div>
          <label class="form-full">
            <span>{{ tr.books.cover }}</span>
            <input v-model="bookForm.cover" placeholder="https://… or path" />
          </label>
          <label class="form-full">
            <span>{{ tr.books.synopsis }}</span>
            <textarea v-model="bookForm.synopsis" rows="5" placeholder="Detailed plot description" />
          </label>
          <label class="form-full">
            <span>{{ tr.books.synopsisVersions }}</span>
            <textarea v-model="bookForm.synopsis_versions" rows="3" placeholder="Other versions of the synopsis" />
          </label>
          <label class="form-full">
            <span>{{ tr.books.summary }}</span>
            <textarea v-model="bookForm.summary" rows="2" />
          </label>
          <label class="form-full">
            <span>{{ tr.books.authorNotes }}</span>
            <textarea v-model="bookForm.author_notes" rows="4" />
          </label>
          <template v-if="bookForm.id">
            <div class="form-section">
              <h3 class="form-section-title">{{ tr.books.mainStorylines }}</h3>
              <ul v-if="bookForm.storylines.length" class="form-list">
                <li v-for="s in bookForm.storylines" :key="s.id" class="form-list-item">
                  <span>{{ s.name }}</span>
                  <button type="button" class="icon-btn" @click="deleteBookStoryline(s.id)">✕</button>
                </li>
              </ul>
              <div class="form-inline-add">
                <input v-model="bookStorylineNew.name" :placeholder="tr.books.storylineName" />
                <input v-model="bookStorylineNew.description" placeholder="Description (optional)" class="form-inline-desc" />
                <button type="button" class="btn primary" @click="addBookStoryline">{{ tr.books.addStoryline }}</button>
              </div>
            </div>
            <div class="form-section">
              <h3 class="form-section-title">{{ tr.books.chapters }}</h3>
              <ul v-if="bookForm.chapters.length" class="form-list">
                <li v-for="c in bookForm.chapters" :key="c.id" class="form-list-item">
                  <span>{{ c.title }}</span>
                  <button type="button" class="icon-btn" @click="deleteBookChapter(c.id)">✕</button>
                </li>
              </ul>
              <div class="form-inline-add">
                <input v-model="bookChapterNew.title" :placeholder="tr.books.chapterTitle" />
                <input v-model="bookChapterNew.summary" placeholder="Summary (optional)" class="form-inline-desc" />
                <button type="button" class="btn primary" @click="addBookChapter">{{ tr.books.addChapter }}</button>
              </div>
            </div>
          </template>
          <div class="form-footer">
            <button type="button" class="btn ghost" @click="closeForm">{{ tr.books.clear }}</button>
            <button type="submit" class="btn primary">
              {{ bookForm.id ? tr.books.save : tr.books.add }}
            </button>
          </div>
        </form>
        <!-- Character form is now a separate page -->
        <form
          v-if="activeForm === 'locations'"
          class="card card-form card-form-wide"
          @submit.prevent="saveLocation"
        >
          <header class="form-header">
            <div>
              <h2 class="form-title">
                {{ locationForm.id ? tr.locations.formTitleEdit : tr.locations.formTitleNew }}
              </h2>
              <p class="form-subtitle">{{ tr.locations.formSubtitle }}</p>
            </div>
            <button type="button" class="modal-close-btn" @click="closeForm">✕</button>
          </header>
          <div class="form-grid">
            <label>
              <span>{{ tr.locations.name }}</span>
              <input v-model="locationForm.name" required />
            </label>
            <label>
              <span>{{ tr.locations.vibe }}</span>
              <input v-model="locationForm.vibe" :placeholder="tr.locations.vibePlaceholder" />
            </label>
          </div>
          <div class="form-grid">
            <label>
              <span>{{ tr.locations.aestheticTags }}</span>
              <input v-model="locationForm.aesthetic_tags" />
            </label>
            <label>
              <span>{{ tr.locations.accentColor }}</span>
              <input
                v-model="locationForm.color_accent"
                type="text"
                :placeholder="tr.locations.accentPlaceholder"
              />
            </label>
          </div>
          <label class="form-full">
            <span>{{ tr.locations.book }}</span>
            <select v-model.number="locationForm.book_id">
              <option :value="null">{{ tr.locations.unattached }}</option>
              <option v-for="book in books" :key="book.id" :value="book.id">
                {{ book.title }}
              </option>
            </select>
          </label>
          <label class="form-full">
            <span>{{ tr.locations.description }}</span>
            <textarea v-model="locationForm.description" rows="3" />
          </label>
          <div class="form-footer">
            <button type="button" class="btn ghost" @click="closeForm">
              {{ tr.locations.clear }}
            </button>
            <button type="submit" class="btn primary">
              {{ locationForm.id ? tr.locations.save : tr.locations.add }}
            </button>
          </div>
        </form>
        <form v-if="activeForm === 'magic'" class="card card-form card-form-wide" @submit.prevent="saveMagic">
          <header class="form-header">
            <div>
              <h2 class="form-title">
                {{ magicForm.id ? tr.magic.formTitleEdit : tr.magic.formTitleNew }}
              </h2>
              <p class="form-subtitle">{{ tr.magic.formSubtitle }}</p>
            </div>
            <button type="button" class="modal-close-btn" @click="closeForm">✕</button>
          </header>
          <div class="form-grid">
            <label>
              <span>{{ tr.magic.name }}</span>
              <input v-model="magicForm.name" required />
            </label>
            <label>
              <span>{{ tr.magic.world }}</span>
              <select v-model.number="magicForm.world_id">
                <option :value="null">{{ tr.magic.unattached }}</option>
                <option v-for="world in worlds" :key="world.id" :value="world.id">
                  {{ world.name }}
                </option>
              </select>
            </label>
          </div>
          <div class="form-grid">
            <label>
              <span>{{ tr.magic.aestheticTags }}</span>
              <input v-model="magicForm.aesthetic_tags" />
            </label>
            <label>
              <span>{{ tr.magic.accentColor }}</span>
              <input
                v-model="magicForm.color_accent"
                type="text"
                :placeholder="tr.magic.accentPlaceholder"
              />
            </label>
          </div>
          <label class="form-full">
            <span>{{ tr.magic.corePrinciples }}</span>
            <textarea v-model="magicForm.core_principles" rows="3" />
          </label>
          <label class="form-full">
            <span>{{ tr.magic.limitations }}</span>
            <textarea v-model="magicForm.limitations" rows="3" />
          </label>
          <label class="form-full">
            <span>{{ tr.magic.costSummary }}</span>
            <input v-model="magicForm.cost" :placeholder="tr.magic.costPlaceholder" />
          </label>
          <div class="form-footer">
            <button type="button" class="btn ghost" @click="closeForm">
              {{ tr.magic.clear }}
            </button>
            <button type="submit" class="btn primary">
              {{ magicForm.id ? tr.magic.save : tr.magic.add }}
            </button>
          </div>
        </form>
        <form
          v-if="activeForm === 'timelines'"
          class="card card-form"
          @submit.prevent="saveTimeline"
        >
          <header class="form-header">
            <div>
              <h2 class="form-title">
                {{ timelineForm.id ? tr.timelines.formTitleEdit : tr.timelines.formTitleNew }}
              </h2>
              <p class="form-subtitle">{{ tr.timelines.formSubtitle }}</p>
            </div>
            <button type="button" class="modal-close-btn" @click="closeForm">✕</button>
          </header>
          <div class="form-grid">
            <label>
              <span>{{ tr.timelines.name }}</span>
              <input v-model="timelineForm.name" required />
            </label>
            <label>
              <span>{{ tr.timelines.era }}</span>
              <input v-model="timelineForm.era" :placeholder="tr.timelines.eraPlaceholder" />
            </label>
          </div>
          <div class="form-grid">
            <label>
              <span>{{ tr.timelines.world }}</span>
              <select v-model.number="timelineForm.world_id">
                <option :value="null">{{ tr.timelines.unattached }}</option>
                <option v-for="world in worlds" :key="world.id" :value="world.id">
                  {{ world.name }}
                </option>
              </select>
            </label>
            <label>
              <span>{{ tr.timelines.aestheticTags }}</span>
              <input v-model="timelineForm.aesthetic_tags" />
            </label>
          </div>
          <label class="form-full">
            <span>{{ tr.timelines.description }}</span>
            <textarea v-model="timelineForm.description" rows="3" />
          </label>
          <div class="form-footer">
            <button type="button" class="btn ghost" @click="closeForm">
              {{ tr.timelines.clear }}
            </button>
            <button type="submit" class="btn primary">
              {{ timelineForm.id ? tr.timelines.save : tr.timelines.add }}
            </button>
          </div>
        </form>
        <form
          v-if="activeForm === 'relationships'"
          class="card card-form card-form-wide"
          @submit.prevent="saveRelationship"
        >
          <header class="form-header">
            <div>
              <h2 class="form-title">
                {{ relationshipForm.id ? tr.relationships.formTitleEdit : tr.relationships.formTitleNew }}
              </h2>
              <p class="form-subtitle">{{ tr.relationships.formSubtitle }}</p>
            </div>
            <button type="button" class="modal-close-btn" @click="closeForm">✕</button>
          </header>
          <div class="form-grid">
            <label>
              <span>{{ tr.relationships.from }}</span>
              <select v-model.number="relationshipForm.source_character_id" required>
                <option :value="null" disabled>{{ tr.relationships.selectCharacter }}</option>
                <option v-for="c in characters" :key="c.id" :value="c.id">
                  {{ c.name }}
                </option>
              </select>
            </label>
            <label>
              <span>{{ tr.relationships.to }}</span>
              <select v-model.number="relationshipForm.target_character_id" required>
                <option :value="null" disabled>{{ tr.relationships.selectCharacter }}</option>
                <option v-for="c in characters" :key="c.id" :value="c.id">
                  {{ c.name }}
                </option>
              </select>
            </label>
          </div>
          <div class="form-grid">
            <label>
              <span>{{ tr.relationships.label }}</span>
              <input
                v-model="relationshipForm.label"
                :placeholder="tr.relationships.labelPlaceholder"
              />
            </label>
            <label>
              <span>{{ tr.relationships.intensity }}</span>
              <input v-model.number="relationshipForm.intensity" type="number" min="1" max="10" />
            </label>
          </div>
          <label class="form-full">
            <span>{{ tr.relationships.tags }}</span>
            <input v-model="relationshipForm.aesthetic_tags" />
          </label>
          <label class="form-full">
            <span>{{ tr.relationships.notes }}</span>
            <textarea v-model="relationshipForm.notes" rows="3" />
          </label>
          <div class="form-footer">
            <button type="button" class="btn ghost" @click="closeForm">
              {{ tr.relationships.clear }}
            </button>
            <button type="submit" class="btn primary">
              {{ relationshipForm.id ? tr.relationships.save : tr.relationships.add }}
            </button>
          </div>
        </form>
        <form
          v-if="activeForm === 'races'"
          class="card card-form card-form-wide"
          @submit.prevent="saveRace"
        >
          <header class="form-header">
            <div>
              <h2 class="form-title">
                {{ raceForm.id ? tr.races.formTitleEdit : tr.races.formTitleNew }}
              </h2>
              <p class="form-subtitle">{{ tr.races.formSubtitle }}</p>
            </div>
            <button type="button" class="modal-close-btn" @click="closeForm">✕</button>
          </header>
          <div class="form-grid">
            <label>
              <span>{{ tr.races.name }}</span>
              <input v-model="raceForm.name" required />
            </label>
            <label>
              <span>{{ tr.races.origin }}</span>
              <input v-model="raceForm.origin" placeholder="evolution, created by gods, mutation, migrants…" />
            </label>
          </div>
          <label class="form-full">
            <span>{{ tr.races.description }}</span>
            <textarea v-model="raceForm.description" rows="3" />
          </label>
          <label class="form-full">
            <span>{{ tr.races.appearance }}</span>
            <textarea v-model="raceForm.appearance" rows="3" placeholder="height, build, skin/coat color, distinctive features" />
          </label>
          <label class="form-full">
            <span>{{ tr.races.physiology }}</span>
            <textarea v-model="raceForm.physiology" rows="3" placeholder="lifespan, diet, reproduction, vulnerabilities" />
          </label>
          <label class="form-full">
            <span>{{ tr.races.cultureTraditions }}</span>
            <textarea v-model="raceForm.culture_traditions" rows="3" placeholder="rituals, holidays, taboos, art, cuisine" />
          </label>
          <label class="form-full">
            <span>{{ tr.races.socialStructure }}</span>
            <textarea v-model="raceForm.social_structure" rows="2" placeholder="chiefs, kings, councils, caste system" />
          </label>
          <label class="form-full">
            <span>{{ tr.races.relationsWithOtherRaces }}</span>
            <textarea v-model="raceForm.relations_with_other_races" rows="2" placeholder="friendship, enmity, slavery, trade" />
          </label>
          <div class="form-grid">
            <label>
              <span>{{ tr.races.homeWorld }}</span>
              <select v-model.number="raceForm.home_world_id">
                <option :value="null">{{ tr.races.unattached }}</option>
                <option v-for="world in worlds" :key="world.id" :value="world.id">
                  {{ world.name }}
                </option>
              </select>
            </label>
            <label>
              <span>{{ tr.races.homeRegion }}</span>
              <select v-model.number="raceForm.home_location_id">
                <option :value="null">{{ tr.races.unattached }}</option>
                <option v-for="loc in locations" :key="loc.id" :value="loc.id">
                  {{ loc.name }}
                </option>
              </select>
            </label>
            <label>
              <span>{{ tr.races.language }}</span>
              <select v-model.number="raceForm.language_id">
                <option :value="null">{{ tr.races.unattached }}</option>
                <option v-for="lang in languages" :key="lang.id" :value="lang.id">
                  {{ lang.name }}
                </option>
              </select>
            </label>
          </div>
          <label class="form-full">
            <span>{{ tr.races.famousRepresentatives }}</span>
            <select v-model="raceForm.character_ids" multiple class="multi-select">
              <option v-for="ch in characters" :key="ch.id" :value="ch.id">
                {{ ch.name }}
              </option>
            </select>
            <p class="meta" style="margin-top: 0.35rem; font-size: 0.95rem;">{{ tr.characters.bookIdsHint }}</p>
          </label>
          <div class="form-footer">
            <button type="button" class="btn ghost" @click="closeForm">{{ tr.races.clear }}</button>
            <button type="submit" class="btn primary">
              {{ raceForm.id ? tr.races.save : tr.races.add }}
            </button>
          </div>
        </form>
      </div>
    </main>
  </div>
</template>

<style scoped>
/* ──────────────────── Global shell ──────────────────── */
.app-shell {
  min-height: 100vh;
  display: grid;
  grid-template-columns: 280px minmax(0, 1fr);
  background:
    radial-gradient(ellipse at 10% 0%, rgba(99, 102, 241, 0.08) 0%, transparent 50%),
    radial-gradient(ellipse at 90% 100%, rgba(236, 72, 153, 0.06) 0%, transparent 50%),
    linear-gradient(160deg, #0f172a, #020617 55%);
  color: #e2e8f0;
  font-family: 'Inter', system-ui, -apple-system, BlinkMacSystemFont, sans-serif;
  font-size: 1.08rem;
  line-height: 1.6;
}

/* ──────────────────── Collapsed nav ──────────────────── */
.app-shell.nav-collapsed {
  grid-template-columns: 68px minmax(0, 1fr);
}

.app-shell.nav-collapsed .sidebar {
  padding: 1.2rem 0.5rem;
  min-width: 68px;
  width: 68px;
  align-items: center;
  gap: 1rem;
}

.app-shell.nav-collapsed .sidebar .brand {
  justify-content: center;
  padding: 0.25rem 0;
}

.app-shell.nav-collapsed .sidebar-nav .nav-item {
  justify-content: center;
  padding: 0.65rem;
  min-width: 42px;
}

.app-shell.nav-collapsed .nav-icon {
  margin: 0 auto;
  font-size: 1.4rem;
}

/* ──────────────────── Sidebar ──────────────────── */
.sidebar {
  padding: 1.8rem 1.2rem;
  width: 280px;
  min-width: 280px;
  border-right: 1px solid rgba(148, 163, 184, 0.15);
  backdrop-filter: blur(24px);
  background: linear-gradient(180deg, rgba(15, 23, 42, 0.97) 0%, rgba(15, 23, 42, 0.92) 100%);
  display: flex;
  flex-direction: column;
  gap: 1.6rem;
  transition: width 0.25s ease, min-width 0.25s ease, padding 0.25s ease;
}

.app-shell.nav-collapsed .sidebar {
  width: 68px;
  min-width: 68px;
}

.brand {
  display: flex;
  align-items: center;
  gap: 0.75rem;
  letter-spacing: 0.06em;
  text-transform: uppercase;
  font-size: 0.95rem;
  color: #94a3b8;
}

.brand-row {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 0.75rem;
}

.app-shell.nav-collapsed .brand-row {
  flex-direction: column;
  align-items: center;
}

.dot {
  width: 12px;
  height: 12px;
  border-radius: 999px;
  background: radial-gradient(circle at 30% 30%, #f97316, #ec4899);
  box-shadow: 0 0 20px rgba(236, 72, 153, 0.7);
}

.title {
  font-weight: 700;
  font-size: 1.05rem;
  color: #e2e8f0;
}

.subtitle {
  font-size: 1.05rem;
  color: #94a3b8;
  max-width: 18rem;
}

/* ──────────────────── Navigation ──────────────────── */
.nav {
  display: flex;
  flex-direction: column;
  gap: 0.4rem;
}

.sidebar-nav .nav-item {
  justify-content: flex-start;
}

.nav-icon {
  width: 1.8rem;
  text-align: center;
  font-size: 1.3rem;
}

.nav-divider {
  height: 1px;
  background: linear-gradient(to right, transparent, rgba(148, 163, 184, 0.4), transparent);
  margin: 0.35rem 0;
}

.nav-item {
  border-radius: 1rem;
  border: 1px solid transparent;
  padding: 0.65rem 1.05rem;
  display: flex;
  align-items: center;
  gap: 0.85rem;
  font-size: 1.05rem;
  font-weight: 500;
  color: #cbd5e1;
  background: transparent;
  cursor: pointer;
  transition: all 0.2s ease;
}

.nav-item:hover {
  border-color: rgba(148, 163, 184, 0.35);
  background: rgba(30, 41, 59, 0.6);
  color: #f1f5f9;
}

.nav-item.active {
  border-color: rgba(168, 85, 247, 0.6);
  background: linear-gradient(135deg, rgba(168, 85, 247, 0.15), rgba(236, 72, 153, 0.1));
  color: #f1f5f9;
  box-shadow: 0 0 20px rgba(168, 85, 247, 0.1);
}

.nav-pill {
  font-size: 0.78rem;
  text-transform: uppercase;
  letter-spacing: 0.14em;
  color: #94a3b8;
}

/* ──────────────────── Hint box ──────────────────── */
.hint {
  margin-top: auto;
  padding: 1.1rem 1.2rem;
  border-radius: 1.25rem;
  background: linear-gradient(145deg, rgba(52, 211, 153, 0.1), rgba(15, 23, 42, 0.9));
  border: 1px solid rgba(52, 211, 153, 0.25);
}

.hint-title {
  font-size: 0.85rem;
  text-transform: uppercase;
  letter-spacing: 0.12em;
  color: #6ee7b7;
  margin-bottom: 0.45rem;
  font-weight: 600;
}

.hint-body {
  font-size: 1.02rem;
  color: #e2e8f0;
  line-height: 1.6;
}

/* ──────────────────── Main content area ──────────────────── */
.main {
  padding: 2rem 3rem 3rem;
  display: flex;
  flex-direction: column;
  gap: 2rem;
  overflow-x: hidden;
}

.main-header {
  display: flex;
  align-items: center;
  justify-content: flex-end;
  padding-bottom: 0.75rem;
}

.page-heading {
  grid-column: 1 / -1;
  margin-bottom: 0.75rem;
}

.page-heading-row {
  display: flex;
  align-items: flex-start;
  justify-content: space-between;
  gap: 1.5rem;
}

.page-create-btn {
  flex-shrink: 0;
  white-space: nowrap;
  margin-top: 0.25rem;
}

.page-heading h1 {
  font-size: 2.4rem;
  font-weight: 700;
  letter-spacing: 0.04em;
  color: #f1f5f9;
  line-height: 1.15;
}

.page-heading p {
  margin-top: 0.55rem;
  font-size: 1.15rem;
  color: #94a3b8;
  max-width: 44rem;
  line-height: 1.6;
}

.page-heading-full {
  grid-column: 1 / -1;
}

.header-controls {
  display: flex;
  flex-direction: column;
  align-items: flex-end;
  gap: 0.75rem;
}

.header-icon-row {
  display: flex;
  gap: 0.65rem;
  align-items: center;
}

.create-wrapper {
  position: relative;
}

.create-menu {
  position: absolute;
  top: calc(100% + 0.5rem);
  right: 0;
  min-width: 200px;
  background: linear-gradient(160deg, rgba(30, 41, 59, 0.98), rgba(15, 23, 42, 0.99));
  border: 1px solid rgba(148, 163, 184, 0.3);
  border-radius: 1.25rem;
  padding: 0.5rem;
  box-shadow: 0 20px 50px rgba(0, 0, 0, 0.6);
  z-index: 50;
  display: flex;
  flex-direction: column;
  gap: 0.15rem;
}

.create-menu button {
  width: 100%;
  text-align: left;
  padding: 0.65rem 1.1rem;
  border-radius: 0.85rem;
  font-size: 1.05rem;
  font-weight: 500;
  color: #e2e8f0;
  transition: background 0.15s;
}

.create-menu button:hover {
  background: rgba(129, 140, 248, 0.15);
  color: #f1f5f9;
}

.filters {
  display: flex;
  gap: 1.2rem;
  margin-bottom: 0.5rem;
  align-items: flex-end;
}

.filters label {
  display: flex;
  flex-direction: column;
  gap: 0.3rem;
}

.filters select {
  min-width: 200px;
  padding: 0.65rem 1rem;
  font-size: 1.05rem;
}

.lang-toggle {
  border-radius: 999px;
  border: 1px solid rgba(148, 163, 184, 0.5);
  background: rgba(15, 23, 42, 0.7);
  color: #e5e7eb;
  font-size: 0.95rem;
  padding: 0.5rem 1.1rem;
  cursor: pointer;
  transition: background 0.18s, border-color 0.18s;
}

.lang-toggle:hover {
  background: rgba(30, 41, 59, 0.9);
  border-color: rgba(148, 163, 184, 0.8);
}

/* ──────────────────── Grids ──────────────────── */
.grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(340px, 1fr));
  gap: 2rem;
}

/* ──────────────────── Cards ──────────────────── */
.card {
  border-radius: 1.5rem;
  border: 1px solid rgba(148, 163, 184, 0.3);
  padding: 1.75rem 1.8rem 1.6rem;
  background: linear-gradient(145deg, rgba(30, 41, 59, 0.85), rgba(15, 23, 42, 0.95));
  box-shadow: 0 20px 50px rgba(0, 0, 0, 0.5);
  display: flex;
  flex-direction: column;
  gap: 0.85rem;
  transition: transform 0.22s ease, box-shadow 0.22s ease;
}

.card:hover {
  transform: translateY(-3px);
  box-shadow: 0 28px 64px rgba(0, 0, 0, 0.6);
}

.card-header-row {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 1rem;
}

.row {
  display: flex;
  align-items: center;
  gap: 0.9rem;
}

/* ──────────────────── Modal form cards ──────────────────── */
.card-form {
  border-style: solid;
  border-color: rgba(129, 140, 248, 0.35);
  background: linear-gradient(160deg, rgba(30, 41, 59, 0.95), rgba(15, 23, 42, 0.98));
  width: 100%;
}

.modal-open .card-form {
  position: fixed;
  top: 50%;
  left: 50%;
  transform: translate(-50%, -50%);
  z-index: 40;
  max-width: min(640px, 100vw - 2rem);
  max-height: min(92vh, 100vh - 1.5rem);
  width: 100%;
  overflow-y: auto;
  pointer-events: auto;
  border-radius: 1.75rem;
  padding: 2.2rem 2.5rem 2rem;
  box-shadow: 0 32px 80px rgba(0, 0, 0, 0.7), 0 0 0 1px rgba(129, 140, 248, 0.3);
}

.modal-open .card-form.card-form-wide {
  max-width: min(960px, 100vw - 2rem);
}

.modal-open .card-form::-webkit-scrollbar {
  width: 6px;
}

.modal-open .card-form::-webkit-scrollbar-thumb {
  background: rgba(148, 163, 184, 0.3);
  border-radius: 999px;
}

.card-clickable {
  cursor: pointer;
}

.card-clickable:hover h2 {
  color: #a5b4fc;
}

/* ──────────────────── Banners ──────────────────── */
.banner {
  border-radius: 1rem;
  padding: 0.9rem 1.5rem;
  font-size: 1.1rem;
  border: 1px solid transparent;
  max-width: 38rem;
}

.banner-soft {
  background: rgba(15, 23, 42, 0.6);
  border-color: rgba(148, 163, 184, 0.45);
  color: #e5e7eb;
}

.banner-error {
  background: rgba(127, 29, 29, 0.6);
  border-color: rgba(248, 113, 113, 0.7);
  color: #fee2e2;
}

/* ──────────────────── Form controls ──────────────────── */
.form-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
  gap: 1.2rem;
}

.multi-select {
  min-height: 7.5rem;
  padding: 0.55rem;
}

.form-full {
  margin-top: 0.65rem;
}

.form-header {
  display: flex;
  align-items: flex-start;
  justify-content: space-between;
  gap: 1rem;
  margin-bottom: 0.75rem;
}

.form-title {
  font-size: 1.5rem;
  font-weight: 700;
  color: #f1f5f9;
}

.form-subtitle {
  font-size: 1.1rem;
  color: #94a3b8;
  margin-top: 0.3rem;
  line-height: 1.5;
}

.modal-close-btn {
  flex-shrink: 0;
  width: 40px;
  height: 40px;
  border-radius: 999px;
  border: 1px solid rgba(148, 163, 184, 0.35);
  background: rgba(30, 41, 59, 0.6);
  color: #94a3b8;
  font-size: 1.1rem;
  display: flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  transition: background 0.15s, color 0.15s, border-color 0.15s;
}

.modal-close-btn:hover {
  background: rgba(51, 65, 85, 0.9);
  color: #f1f5f9;
  border-color: rgba(148, 163, 184, 0.6);
}

.form-section {
  padding: 1.4rem 0;
  border-top: 1px solid rgba(148, 163, 184, 0.12);
  display: flex;
  flex-direction: column;
  gap: 1rem;
}

.form-section:first-of-type {
  border-top: none;
  padding-top: 0.5rem;
}

.form-section-title {
  font-size: 1.12rem;
  font-weight: 600;
  color: #a5b4fc;
  letter-spacing: 0.03em;
  margin-bottom: 0.15rem;
}

.form-list {
  list-style: none;
  padding: 0;
  margin: 0;
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
}

.form-list-item {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0.5rem 0.75rem;
  background: rgba(30, 41, 59, 0.5);
  border-radius: 0.75rem;
  font-size: 1.05rem;
}

.form-inline-add {
  display: flex;
  flex-wrap: wrap;
  gap: 0.5rem;
  align-items: center;
}

.form-inline-add input:first-of-type {
  min-width: 12rem;
}

.form-inline-desc {
  flex: 1;
  min-width: 10rem;
}

.form-row-with-action {
  display: flex;
  flex-wrap: wrap;
  gap: 0.65rem;
  align-items: flex-start;
}

.form-row-with-action textarea {
  flex: 1;
  min-width: 14rem;
}

.hidden-file-input {
  position: absolute;
  width: 0;
  height: 0;
  opacity: 0;
  pointer-events: none;
}

.label-span {
  display: block;
  font-size: 1.02rem;
  font-weight: 500;
  letter-spacing: 0.03em;
  color: #94a3b8;
  margin-bottom: 0.4rem;
}

.goals-list {
  display: flex;
  flex-direction: column;
  gap: 0.65rem;
  margin-bottom: 0.65rem;
}

.goal-item {
  display: flex;
  gap: 0.6rem;
  align-items: flex-start;
}

.goal-item textarea {
  flex: 1;
  min-height: 3rem;
}

label span {
  display: block;
  font-size: 1.02rem;
  font-weight: 500;
  letter-spacing: 0.03em;
  color: #94a3b8;
  margin-bottom: 0.4rem;
}

input,
select,
textarea {
  width: 100%;
  border-radius: 1rem;
  border: 1px solid rgba(148, 163, 184, 0.35);
  background: rgba(15, 23, 42, 0.6);
  color: #f1f5f9;
  padding: 0.85rem 1.15rem;
  font-size: 1.1rem;
  line-height: 1.55;
  outline: none;
  transition: border-color 0.18s, box-shadow 0.18s;
}

input:focus,
select:focus,
textarea:focus {
  border-color: rgba(129, 140, 248, 0.8);
  box-shadow: 0 0 0 3px rgba(129, 140, 248, 0.18);
}

textarea {
  min-height: 5rem;
  resize: vertical;
}

.form-footer {
  margin-top: 1.75rem;
  padding-top: 1.25rem;
  border-top: 1px solid rgba(148, 163, 184, 0.12);
  display: flex;
  justify-content: flex-end;
  gap: 0.85rem;
}

/* ──────────────────── Buttons ──────────────────── */
.btn {
  border-radius: 999px;
  padding: 0.75rem 1.8rem;
  font-size: 1.08rem;
  font-weight: 500;
  border: 1px solid transparent;
  cursor: pointer;
  transition: transform 0.15s, box-shadow 0.15s, background 0.18s;
}

.btn:hover {
  transform: translateY(-1px);
}

.btn.primary {
  background: linear-gradient(135deg, #ec4899, #a855f7);
  color: white;
  box-shadow: 0 6px 24px rgba(168, 85, 247, 0.35);
}

.btn.primary:hover {
  box-shadow: 0 10px 32px rgba(168, 85, 247, 0.5);
}

.btn.ghost {
  background: rgba(30, 41, 59, 0.6);
  color: #e5e7eb;
  border-color: rgba(148, 163, 184, 0.5);
}

.btn.ghost:hover {
  background: rgba(30, 41, 59, 0.9);
}

.card-magic .subtle,
.card-relationship .subtle {
  color: #94a3b8;
  font-size: 1.05rem;
}

/* ──────────────────── Icon buttons ──────────────────── */
.icon-btn {
  border-radius: 999px;
  border: 1px solid rgba(148, 163, 184, 0.4);
  background: rgba(30, 41, 59, 0.7);
  color: #e5e7eb;
  font-size: 1.15rem;
  width: 42px;
  height: 42px;
  display: flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  transition: background 0.18s, border-color 0.18s;
}

.icon-btn:hover {
  background: rgba(51, 65, 85, 0.9);
  border-color: rgba(148, 163, 184, 0.7);
}

.nav-toggle-btn {
  flex-shrink: 0;
}

/* ──────────────────── Modal ──────────────────── */
.modal-backdrop {
  position: fixed;
  inset: 0;
  background: radial-gradient(ellipse at center, rgba(15, 23, 42, 0.92), rgba(2, 6, 23, 0.99));
  backdrop-filter: blur(20px);
  z-index: 30;
}

.modal-form-wrapper {
  position: fixed;
  inset: 0;
  z-index: 35;
  pointer-events: none;
}

.modal-form-wrapper .card-form {
  pointer-events: auto;
}

.modal-open .main {
  position: relative;
}

/* ──────────────────── Relationship layout ──────────────────── */
.relationship-layout {
  display: grid;
  grid-template-columns: minmax(0, 1.1fr) minmax(0, 1.1fr);
  gap: 1.5rem;
  align-items: flex-start;
}

.relationship-graph {
  padding-bottom: 1.5rem;
}

.graph-svg {
  margin-top: 0.8rem;
  width: 100%;
}

.graph-label {
  font-size: 0.9rem;
  fill: #e5e7eb;
}

.relationship-list {
  padding-bottom: 0.5rem;
}

.relationship-items {
  list-style: none;
  margin: 0.7rem 0 0;
  padding: 0;
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
}

.relationship-items li {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 1rem;
  padding: 0.55rem 0.4rem;
  border-bottom: 1px solid rgba(148, 163, 184, 0.2);
  cursor: pointer;
  border-radius: 0.75rem;
  transition: background 0.15s;
}

.relationship-items li:hover {
  background: rgba(30, 41, 59, 0.5);
}

.small-chip {
  margin-left: 0.5rem;
  padding: 0.18rem 0.6rem;
  border-radius: 999px;
  border: 1px solid rgba(248, 250, 252, 0.25);
  font-size: 0.88rem;
}

/* ──────────────────── Card inner typography ──────────────────── */
.card header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 1rem;
}

.card h2 {
  font-size: 1.3rem;
  font-weight: 600;
  transition: color 0.15s;
}

.pill {
  font-size: 0.82rem;
  text-transform: uppercase;
  letter-spacing: 0.13em;
  padding: 0.35rem 0.9rem;
  border-radius: 999px;
  border: 1px solid rgba(148, 163, 184, 0.45);
  color: #a5b4fc;
}

.pill-status {
  margin-left: 0.5rem;
  font-size: 0.75rem;
  opacity: 0.9;
}

.card-book-cover {
  width: 100%;
  aspect-ratio: 3/4;
  border-radius: 1rem 1rem 0 0;
  overflow: hidden;
  background: rgba(30, 41, 59, 0.6);
  cursor: pointer;
}

.card-book-cover img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.card-book-cover img.pic-failed {
  display: none;
}

.card-book-working {
  display: block;
  font-size: 0.95rem;
  color: #94a3b8;
  margin-top: 0.25rem;
}

.meta {
  font-size: 1.08rem;
  color: #93c5fd;
}

.body {
  font-size: 1.1rem;
  color: #e2e8f0;
  line-height: 1.6;
}

.tags {
  margin-top: 0.3rem;
  font-size: 0.95rem;
  color: #a5b4fc;
}

.card-location header {
  align-items: center;
}

/* ──────────────────── Character portrait cards ──────────────────── */
.character-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(260px, 1fr));
  gap: 2rem;
}

.character-card {
  border-radius: 1.5rem;
  border: 1px solid rgba(148, 163, 184, 0.3);
  background: linear-gradient(160deg, rgba(30, 41, 59, 0.85), rgba(15, 23, 42, 0.95));
  box-shadow: 0 20px 50px rgba(0, 0, 0, 0.5);
  display: flex;
  flex-direction: column;
  overflow: hidden;
  cursor: pointer;
  transition: transform 0.24s ease, box-shadow 0.24s ease;
}

.character-card:hover {
  transform: scale(1.045);
  box-shadow: 0 28px 70px rgba(0, 0, 0, 0.65), 0 0 0 1px rgba(129, 140, 248, 0.35);
  z-index: 2;
}

.character-card-hero {
  width: 100%;
  aspect-ratio: 3 / 4;
  background: radial-gradient(circle at 30% 20%, #fef9c3, var(--accent));
  position: relative;
  overflow: hidden;
  flex-shrink: 0;
}

.character-card-hero-img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  display: block;
  transition: transform 0.3s ease;
}

.character-card:hover .character-card-hero-img {
  transform: scale(1.06);
}

.character-card-hero-img.pic-failed {
  display: none;
}

.card-hero-arrow {
  position: absolute;
  top: 50%;
  transform: translateY(-50%);
  width: 32px;
  height: 32px;
  border-radius: 999px;
  border: 1px solid rgba(15, 23, 42, 0.9);
  background: rgba(15, 23, 42, 0.7);
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 1.2rem;
  color: #e5e7eb;
  cursor: pointer;
  padding: 0;
}

.card-hero-arrow:hover {
  background: rgba(15, 23, 42, 0.9);
}

.card-hero-arrow-left {
  left: 0.6rem;
}

.card-hero-arrow-right {
  right: 0.6rem;
}

.character-card-body {
  padding: 1.2rem 1.3rem 1.3rem;
  display: flex;
  flex-direction: column;
  gap: 0.4rem;
}

.character-card-name {
  font-size: 1.3rem;
  font-weight: 700;
  color: #f1f5f9;
}

.character-card-role {
  font-size: 1.02rem;
  color: #93c5fd;
}

.character-card-chips {
  display: flex;
  flex-wrap: wrap;
  gap: 0.4rem;
  margin-top: 0.3rem;
}

.chip {
  font-size: 0.82rem;
  text-transform: uppercase;
  letter-spacing: 0.08em;
  padding: 0.28rem 0.75rem;
  border-radius: 999px;
  border: 1px solid rgba(148, 163, 184, 0.35);
  color: #a5b4fc;
  background: rgba(30, 41, 59, 0.5);
}

.chip-status {
  border-color: rgba(236, 72, 153, 0.4);
  color: #f9a8d4;
  background: rgba(236, 72, 153, 0.1);
}

.character-card-occupation {
  font-size: 0.98rem;
  color: #94a3b8;
  margin-top: 0.2rem;
}

.character-card-desc {
  font-size: 1.02rem;
  color: #e2e8f0;
  display: -webkit-box;
  -webkit-line-clamp: 3;
  -webkit-box-orient: vertical;
  overflow: hidden;
  line-height: 1.55;
  margin-top: 0.3rem;
}

.character-card-books {
  font-size: 0.92rem;
  color: #a5b4fc;
  margin-top: auto;
  padding-top: 0.5rem;
  border-top: 1px solid rgba(148, 163, 184, 0.18);
}

/* ──────────────────── Small elements ──────────────────── */
.avatar {
  width: 40px;
  height: 40px;
  border-radius: 999px;
  background: radial-gradient(circle at 30% 20%, #fef9c3, var(--accent));
  box-shadow: 0 0 20px color-mix(in srgb, var(--accent) 40%, transparent);
}

.swatch {
  width: 48px;
  height: 32px;
  border-radius: 999px;
  background: linear-gradient(135deg, var(--accent), #0f172a);
  box-shadow: 0 0 28px color-mix(in srgb, var(--accent) 45%, transparent);
}

/* ──────────────────── World detail ──────────────────── */
.world-detail {
  display: flex;
  flex-direction: column;
  gap: 2rem;
}

.world-detail-layout {
  display: flex;
  flex-direction: column;
  gap: 2rem;
}

.world-summary {
  padding: 2rem 2.2rem;
}

.world-summary h2 {
  font-size: 1.6rem;
}

.world-detail h3 {
  font-size: 1.4rem;
  font-weight: 600;
  color: #f1f5f9;
  margin-bottom: 1rem;
}

/* ──────────────────── Character form page ──────────────────── */
.char-form-page {
  width: 100%;
}

.char-form-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 1.5rem;
  align-items: flex-start;
}

.cfp-col {
  display: flex;
  flex-direction: column;
  gap: 1.5rem;
}

.cfp-section {
  padding: 1.5rem 1.7rem;
  display: flex;
  flex-direction: column;
  gap: 0.85rem;
}

.cfp-section .form-section-title {
  margin-bottom: 0.3rem;
}

.cfp-full-width {
  grid-column: 1 / -1;
}

.cfp-footer {
  grid-column: 1 / -1;
  display: flex;
  justify-content: flex-end;
  gap: 0.85rem;
  padding-top: 1rem;
  border-top: 1px solid rgba(148, 163, 184, 0.12);
}

.cfp-char-picker {
  display: flex;
  flex-wrap: wrap;
  gap: 0.5rem;
  margin-bottom: 0.75rem;
}

.cfp-char-chip {
  display: flex;
  align-items: center;
  gap: 0.45rem;
  padding: 0.35rem 0.8rem 0.35rem 0.35rem;
  border-radius: 999px;
  border: 1px solid rgba(148, 163, 184, 0.3);
  background: rgba(15, 23, 42, 0.5);
  cursor: pointer;
  font-size: 0.92rem;
  color: #cbd5e1;
  transition: border-color 0.15s, background 0.15s;
}

.cfp-char-chip:hover {
  border-color: rgba(148, 163, 184, 0.6);
  background: rgba(30, 41, 59, 0.7);
}

.cfp-char-chip-active {
  border-color: rgba(168, 85, 247, 0.6);
  background: rgba(168, 85, 247, 0.15);
  color: #f1f5f9;
}

.cfp-chip-avatar {
  width: 26px;
  height: 26px;
  flex-shrink: 0;
}

@media (max-width: 900px) {
  .char-form-grid {
    grid-template-columns: 1fr;
  }
}

/* ──────────────────── Character profile ──────────────────── */
.character-profile {
  display: flex;
  flex-direction: column;
  gap: 2rem;
}

.character-profile-layout {
  display: grid;
  grid-template-columns: 320px minmax(0, 1fr) 340px;
  gap: 2rem;
  align-items: flex-start;
}

.cp-hero-col {
  display: flex;
  flex-direction: column;
  gap: 1.2rem;
  position: sticky;
  top: 2rem;
}

.cp-hero {
  width: 100%;
  aspect-ratio: 3 / 4;
  border-radius: 1.5rem;
  overflow: hidden;
  background: radial-gradient(circle at 30% 20%, #fef9c3, var(--accent));
  box-shadow: 0 20px 50px rgba(0, 0, 0, 0.5);
}

.cp-hero-img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  display: block;
}

.cp-hero-img.pic-failed {
  display: none;
}

.cp-photo-dots {
  margin-top: 0.6rem;
  display: flex;
  gap: 0.4rem;
  justify-content: center;
}

.cp-photo-dot {
  width: 8px;
  height: 8px;
  border-radius: 999px;
  border: none;
  padding: 0;
  background: rgba(148, 163, 184, 0.6);
  cursor: pointer;
}

.cp-photo-dot-active {
  width: 14px;
  background: #a5b4fc;
}

.cp-hero-arrow {
  position: absolute;
  top: 50%;
  transform: translateY(-50%);
  width: 36px;
  height: 36px;
  border-radius: 999px;
  border: 1px solid rgba(15, 23, 42, 0.9);
  background: rgba(15, 23, 42, 0.7);
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 1.4rem;
  color: #e5e7eb;
  cursor: pointer;
  padding: 0;
}

.cp-hero-arrow:hover {
  background: rgba(15, 23, 42, 0.9);
}

.cp-hero-arrow-left {
  left: 0.85rem;
}

.cp-hero-arrow-right {
  right: 0.85rem;
}

.cp-video-list {
  display: flex;
  flex-direction: column;
  gap: 0.75rem;
}

.cp-video {
  width: 100%;
  border-radius: 1rem;
  border: 1px solid rgba(148, 163, 184, 0.4);
  background: #020617;
}

.cp-actions {
  display: flex;
  gap: 0.75rem;
}

.cp-actions .btn {
  flex: 1;
  text-align: center;
}

.cp-tags {
  display: flex;
  flex-wrap: wrap;
  gap: 0.4rem;
}

.cp-info-col {
  display: flex;
  flex-direction: column;
  gap: 1.5rem;
}

.cp-info-col .card {
  padding: 1.5rem 1.7rem;
}

.cp-info-col h3 {
  font-size: 1.2rem;
  font-weight: 600;
  color: #a5b4fc;
  margin-bottom: 0.75rem;
}

.cp-identity h3 {
  font-size: 1.6rem;
  color: #f1f5f9;
  margin-bottom: 0.3rem;
}

.cp-role {
  font-size: 1.1rem;
  color: #93c5fd;
  margin-bottom: 0.5rem;
}

.cp-chips {
  display: flex;
  flex-wrap: wrap;
  gap: 0.4rem;
  margin-bottom: 0.6rem;
}

.cp-names {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 0.5rem 1.5rem;
  margin-top: 0.5rem;
  font-size: 1.05rem;
  color: #e2e8f0;
}

.cp-label {
  display: block;
  font-size: 0.85rem;
  color: #94a3b8;
  font-weight: 500;
}

.cp-text {
  font-size: 1.1rem;
  color: #e2e8f0;
  line-height: 1.65;
  white-space: pre-wrap;
}

.cp-text-muted {
  font-size: 1rem;
  color: #94a3b8;
  line-height: 1.55;
  font-style: italic;
}

.cp-goals {
  list-style: none;
  padding: 0;
  margin: 0;
  display: flex;
  flex-direction: column;
  gap: 0.6rem;
}

.cp-goals li {
  font-size: 1.05rem;
  color: #e2e8f0;
  padding: 0.65rem 1rem;
  border-radius: 1rem;
  background: rgba(15, 23, 42, 0.5);
  border: 1px solid rgba(148, 163, 184, 0.15);
  line-height: 1.5;
}

.cp-sidebar-col {
  display: flex;
  flex-direction: column;
  gap: 1.5rem;
}

.cp-sidebar-col .card {
  padding: 1.3rem 1.4rem;
}

.cp-sidebar-col h3 {
  font-size: 1.1rem;
  font-weight: 600;
  color: #a5b4fc;
  margin-bottom: 0.65rem;
}

.cp-related-char {
  display: flex;
  align-items: center;
  gap: 0.75rem;
  cursor: pointer;
  padding: 0.4rem 0.2rem;
  border-radius: 0.75rem;
  transition: background 0.15s;
}

.cp-related-char:hover {
  background: rgba(30, 41, 59, 0.5);
}

.detail-list {
  list-style: none;
  padding: 0;
  margin: 0;
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
}

.detail-list li {
  display: flex;
  align-items: center;
  gap: 0.75rem;
  padding: 0.45rem 0.3rem;
  border-bottom: 1px solid rgba(148, 163, 184, 0.12);
  font-size: 1.05rem;
  color: #e2e8f0;
}

.detail-list li:last-child {
  border-bottom: none;
}

@media (max-width: 1200px) {
  .character-profile-layout {
    grid-template-columns: 280px minmax(0, 1fr);
  }

  .cp-sidebar-col {
    grid-column: 1 / -1;
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
  }
}

@media (max-width: 768px) {
  .character-profile-layout {
    grid-template-columns: 1fr;
  }

  .cp-hero-col {
    position: static;
  }

  .cp-hero {
    max-width: 360px;
  }

  .cp-sidebar-col {
    grid-template-columns: 1fr;
  }
}

/* ──────────────────── Section dividers ──────────────────── */
section + section {
  padding-top: 0.5rem;
}

/* ──────────────────── Responsive ──────────────────── */
@media (max-width: 900px) {
  .app-shell {
    grid-template-columns: minmax(0, 1fr);
  }

  .sidebar {
    border-right: none;
    border-bottom: 1px solid rgba(148, 163, 184, 0.2);
    flex-direction: column;
    gap: 1.5rem;
  }

  .main {
    padding: 1.75rem 1.25rem 2rem;
  }

  .page-heading h1 {
    font-size: 1.8rem;
  }

  .grid {
    grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
  }

  .character-grid {
    grid-template-columns: repeat(auto-fill, minmax(200px, 1fr));
  }

  .filters {
    margin-top: 0.5rem;
  }

  .relationship-layout {
    grid-template-columns: minmax(0, 1fr);
  }

  .modal-open .card-form,
  .modal-open .card-form.card-form-wide {
    max-width: 100vw;
    max-height: 100vh;
    border-radius: 0;
    padding: 1.5rem 1.25rem;
  }
}
</style>
