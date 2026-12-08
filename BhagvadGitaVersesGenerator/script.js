const newBtn = document.querySelector('#new-quote');
const prevBtn = document.querySelector('#prev-quote');
const nextBtn = document.querySelector('#next-quote');
const goBtn = document.querySelector('#go-btn');
const chapterInput = document.querySelector('#chapter-input');
const verseInput = document.querySelector('#verse-input');

const sanskrit = document.querySelector('.sanskrit');
const quote = document.querySelector('.quote');
const person = document.querySelector('.person');

const maxVersesPerChapter = [
  47, 72, 43, 42, 29, 47, 30, 28, 34, 
  42, 55, 20, 35, 27, 20, 24, 28, 78
];

let currentChapter = 1;
let currentVerse = 1;

async function fetchGitaVerse(chapter, verse) {
  try {
    sanskrit.innerText = "";
    quote.innerText = "Loading divine wisdom...";
    person.innerText = "";

    // Updated to the current API route
    const response = await fetch(`https://vedicscriptures.github.io/bhagavad-gita/${chapter}/${verse}/`);
    
    if (!response.ok) {
      throw new Error("Failed to fetch from API");
    }

    const data = await response.json();
    
    currentChapter = chapter;
    currentVerse = verse;

    // Keep the custom input boxes synced with the current verse
    chapterInput.value = chapter;
    verseInput.value = verse;
    verseInput.max = maxVersesPerChapter[chapter - 1];

    const rawTranslation = data.siva?.et || data.prabhu?.et || "Translation unavailable.";
    const translation = rawTranslation.replace(/\s+/g, ' ').trim();
    
    sanskrit.innerText = data.slok || "";
    quote.innerText = `"${translation}"`;
    person.innerText = `- Bhagavad Gita (Chapter ${chapter}, Verse ${verse})`;
    
  } catch (error) {
    console.error('Error fetching the Gita verse:', error);
    sanskrit.innerText = "";
    quote.innerText = "Oops! Could not fetch the verse right now.";
    person.innerText = "";
  }
}

function getRandomGitaVerse() {
  const randomChapter = Math.floor(Math.random() * 18) + 1;
  const maxVerses = maxVersesPerChapter[randomChapter - 1]; 
  const randomVerse = Math.floor(Math.random() * maxVerses) + 1;
  fetchGitaVerse(randomChapter, randomVerse);
}

function getNextVerse() {
  let nextChapter = currentChapter;
  let nextVerse = currentVerse + 1;

  if (nextVerse > maxVersesPerChapter[nextChapter - 1]) {
    nextChapter++;
    nextVerse = 1;
    if (nextChapter > 18) {
      nextChapter = 1;
    }
  }
  fetchGitaVerse(nextChapter, nextVerse);
}

function getPrevVerse() {
  let prevChapter = currentChapter;
  let prevVerse = currentVerse - 1;

  if (prevVerse < 1) {
    prevChapter--;
    if (prevChapter < 1) {
      prevChapter = 18;
    }
    prevVerse = maxVersesPerChapter[prevChapter - 1];
  }
  fetchGitaVerse(prevChapter, prevVerse);
}

function jumpToCustomVerse() {
  const chapter = parseInt(chapterInput.value, 10);
  const verse = parseInt(verseInput.value, 10);

  if (isNaN(chapter) || chapter < 1 || chapter > 18) {
    alert("Please enter a valid chapter between 1 and 18.");
    return;
  }

  const maxVerses = maxVersesPerChapter[chapter - 1];
  if (isNaN(verse) || verse < 1 || verse > maxVerses) {
    alert(`Chapter ${chapter} only has verses 1 to ${maxVerses}.`);
    return;
  }

  fetchGitaVerse(chapter, verse);
}

// Event Listeners
newBtn.addEventListener('click', getRandomGitaVerse);
nextBtn.addEventListener('click', getNextVerse);
prevBtn.addEventListener('click', getPrevVerse);
goBtn.addEventListener('click', jumpToCustomVerse);

[chapterInput, verseInput].forEach(input => {
  input.addEventListener('keydown', (e) => {
    if (e.key === 'Enter') jumpToCustomVerse();
  });
});

chapterInput.addEventListener('input', () => {
  const ch = parseInt(chapterInput.value, 10);
  if (ch >= 1 && ch <= 18) {
    verseInput.max = maxVersesPerChapter[ch - 1];
    verseInput.placeholder = `1-${maxVersesPerChapter[ch - 1]}`;
  }
});

// Load a random verse on startup
getRandomGitaVerse();
