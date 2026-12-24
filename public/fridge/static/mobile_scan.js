const imageInput = document.getElementById('mobileImageInput');
const previewWrap = document.getElementById('mobilePreview');
const scanButton = document.getElementById('mobileScanBtn');
const saveButton = document.getElementById('mobileSaveBtn');
const sampleToggleButton = document.getElementById('mobileSampleToggleBtn');
const sampleList = document.getElementById('mobileSampleList');
const statusText = document.getElementById('mobileStatusText');
const statusBadge = document.getElementById('mobileStatusBadge');
const errorText = document.getElementById('mobileErrorText');
const resultList = document.getElementById('mobileResultList');

const SAMPLE_GROUP_LABELS = { fridge: '冷蔵庫', cart: '買い物', table: 'テーブル' };

// Error codes returned by /api/recognize and /api/mobile/pantry/save.
const ERROR_TEXT = {
  missing_image: '画像を選んでください。',
  empty_image: '画像を読み込めませんでした。別の画像を選んでください。',
  demo_only: 'この公開デモでは、サンプル画像だけ認識できます。',
  invalid_payload: '送信内容が正しくありません。',
  unknown_error: 'サーバーでエラーが発生しました。',
};

let selectedFile = null;
let latestItems = [];
let selectedSampleUrl = '';

function setStatus(message, badgeText) {
  statusText.textContent = message;
  statusBadge.textContent = badgeText || '';
  statusBadge.classList.toggle('is-hidden', !badgeText);
}

function setError(message) {
  errorText.textContent = message || '';
  errorText.classList.toggle('is-hidden', !message);
}

function clearResults(message = 'まだ結果がありません。') {
  latestItems = [];
  resultList.textContent = '';
  const item = document.createElement('li');
  item.className = 'mobile-result muted';
  item.textContent = message;
  resultList.appendChild(item);
}

function renderResults(items) {
  latestItems = Array.isArray(items) ? items : [];
  if (latestItems.length === 0) {
    clearResults('食材が見つかりませんでした。');
    return;
  }
  resultList.textContent = '';
  latestItems.forEach((item) => {
    const li = document.createElement('li');
    li.className = 'mobile-result';

    const nameWrap = document.createElement('div');
    const nameText = document.createElement('div');
    nameText.textContent = item.name_ja || item.name || '名前なし';
    nameWrap.appendChild(nameText);
    if (item.name_ja && item.name && item.name_ja !== item.name) {
      const subText = document.createElement('small');
      subText.textContent = item.name;
      nameWrap.appendChild(subText);
    }

    const confidence = document.createElement('div');
    confidence.className = 'confidence';
    confidence.textContent = typeof item.confidence === 'number' ? `${Math.round(item.confidence * 100)}%` : '—';

    li.appendChild(nameWrap);
    li.appendChild(confidence);
    resultList.appendChild(li);
  });
}

function setPreview(file) {
  previewWrap.textContent = '';
  if (!file) {
    const helper = document.createElement('span');
    helper.className = 'helper';
    helper.textContent = '選んだ画像をここに表示します。';
    previewWrap.appendChild(helper);
    return;
  }
  const img = document.createElement('img');
  const url = URL.createObjectURL(file);
  img.onload = () => URL.revokeObjectURL(url);
  img.src = url;
  img.alt = '選んだ画像';
  previewWrap.appendChild(img);
}

// Phone photos are several MB; shrink the long side to 1600px before uploading.
async function compressImage(file) {
  if (!file || !file.type.startsWith('image/')) {
    return file;
  }

  const image = new Image();
  const url = URL.createObjectURL(file);
  const loaded = new Promise((resolve, reject) => {
    image.onload = () => resolve();
    image.onerror = () => reject(new Error('image_load_failed'));
  });
  image.src = url;
  await loaded;
  URL.revokeObjectURL(url);

  const maxSize = 1600;
  const { width, height } = image;
  const scale = Math.min(1, maxSize / Math.max(width, height));
  if (scale >= 1) {
    return file;
  }

  const canvas = document.createElement('canvas');
  canvas.width = Math.round(width * scale);
  canvas.height = Math.round(height * scale);
  const ctx = canvas.getContext('2d');
  if (!ctx || !canvas.toBlob) {
    return file;
  }
  ctx.drawImage(image, 0, 0, canvas.width, canvas.height);

  const blob = await new Promise((resolve) => canvas.toBlob(resolve, 'image/jpeg', 0.75));
  if (!blob) {
    return file;
  }
  return new File([blob], file.name || 'upload.jpg', { type: blob.type || 'image/jpeg' });
}

function scanFailed(message) {
  setError(message);
  setStatus('認識できませんでした。');
  clearResults();
}

async function handleScan() {
  setError('');
  const file = selectedFile || (imageInput.files && imageInput.files[0]);
  if (!file) {
    setStatus('画像を選んでください。');
    return;
  }

  scanButton.disabled = true;
  setStatus('認識しています…');
  try {
    const uploadFile = await compressImage(file);
    const formData = new FormData();
    formData.append('image', uploadFile);

    const response = await fetch('/api/recognize', {
      method: 'POST',
      body: formData,
    });
    // An expired session answers with a redirect to the login page instead of JSON.
    if (response.redirected) {
      scanFailed('ログインし直してください。');
      return;
    }
    if (response.status === 413) {
      scanFailed('画像が10MBを超えています。');
      return;
    }
    if (response.status === 504) {
      scanFailed('時間内に結果が返らなかったため、中止しました。');
      return;
    }

    let data = null;
    try {
      data = await response.json();
    } catch (error) {
      scanFailed('サーバーの応答を読み取れませんでした。');
      return;
    }
    if (!response.ok || !data.ok) {
      scanFailed(ERROR_TEXT[data.error] || '画像認識 API でエラーが発生しました。');
      return;
    }
    // mock: the server has no OPENAI_API_KEY and answered with made-up items.
    setStatus(`${data.items.length} 件の食材が見つかりました。`, data.mock ? 'ダミーの結果' : '');
    renderResults(data.items);
  } catch (error) {
    scanFailed('通信できませんでした。');
  } finally {
    scanButton.disabled = false;
  }
}

async function handleSaveToPantry() {
  setError('');
  if (!latestItems.length) {
    setError('先に「認識する」を押してください。');
    return;
  }

  saveButton.disabled = true;
  setStatus('在庫に追加しています…');
  try {
    const response = await fetch('/api/mobile/pantry/save', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({ items: latestItems }),
    });
    const data = await response.json();
    if (!response.ok || !data.ok) {
      setError(ERROR_TEXT[data.error] || '在庫に追加できませんでした。');
      setStatus('在庫に追加できませんでした。');
      return;
    }
    setStatus(`${data.saved} 件を在庫に追加しました。`);
  } catch (error) {
    setError('通信できませんでした。時間をおいて、もう一度お試しください。');
    setStatus('在庫に追加できませんでした。');
  } finally {
    saveButton.disabled = false;
  }
}

function flattenSampleImages(catalog) {
  const images = [];
  if (!Array.isArray(catalog)) {
    return images;
  }
  catalog.forEach((group) => {
    const groupLabel = SAMPLE_GROUP_LABELS[group && group.key] || 'サンプル';
    const list = Array.isArray(group && group.images) ? group.images : [];
    list.forEach((url, index) => {
      images.push({
        url,
        label: `${groupLabel} ${index + 1}`,
      });
    });
  });
  return images;
}

async function fetchSampleAsFile(url) {
  const response = await fetch(url, { credentials: 'same-origin' });
  if (!response.ok) {
    throw new Error('sample_fetch_failed');
  }
  const blob = await response.blob();
  const mimeType = blob.type || 'image/jpeg';
  const ext = mimeType.includes('png') ? 'png' : 'jpg';
  return new File([blob], `sample.${ext}`, { type: mimeType });
}

function renderSampleList() {
  if (!sampleList) {
    return;
  }
  const images = flattenSampleImages(window.mobileDemoCatalog || []);
  sampleList.textContent = '';

  if (!images.length) {
    const empty = document.createElement('div');
    empty.className = 'helper';
    empty.textContent = 'サンプル画像がありません。';
    sampleList.appendChild(empty);
    return;
  }

  images.slice(0, 18).forEach((item) => {
    const btn = document.createElement('button');
    btn.type = 'button';
    btn.className = 'mobile-sample-btn';
    if (item.url === selectedSampleUrl) {
      btn.classList.add('is-selected');
    }

    const img = document.createElement('img');
    img.src = item.url;
    img.alt = '';
    img.loading = 'lazy';

    const text = document.createElement('span');
    text.textContent = item.label;

    btn.appendChild(img);
    btn.appendChild(text);
    btn.addEventListener('click', async () => {
      try {
        setError('');
        setStatus('サンプル画像を読み込んでいます…');
        const sampleFile = await fetchSampleAsFile(item.url);
        selectedSampleUrl = item.url;
        selectedFile = sampleFile;
        setPreview(selectedFile);
        clearResults();
        setStatus(`${item.label} を選びました。「認識する」を押してください。`, 'サンプル');
        renderSampleList();
      } catch (error) {
        setError('サンプル画像を読み込めませんでした。');
        setStatus('画像を選んでください。');
      }
    });

    sampleList.appendChild(btn);
  });
}

function toggleSampleList() {
  if (!sampleList) {
    return;
  }
  sampleList.classList.toggle('is-hidden');
  const open = !sampleList.classList.contains('is-hidden');
  if (sampleToggleButton) {
    sampleToggleButton.textContent = open ? 'サンプル画像を閉じる' : 'サンプル画像を使う';
  }
}

if (imageInput) {
  imageInput.addEventListener('change', (event) => {
    const file = event.target.files && event.target.files[0];
    selectedFile = file || null;
    selectedSampleUrl = '';
    setPreview(selectedFile);
    setStatus(selectedFile ? '「認識する」を押してください。' : '画像を選んでください。');
    setError('');
    clearResults();
    renderSampleList();
  });
}

if (scanButton) {
  scanButton.addEventListener('click', handleScan);
}

if (saveButton) {
  saveButton.addEventListener('click', handleSaveToPantry);
}

if (sampleToggleButton) {
  sampleToggleButton.addEventListener('click', toggleSampleList);
}

clearResults();
renderSampleList();
