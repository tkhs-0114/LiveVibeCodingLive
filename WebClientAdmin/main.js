const API_BASE = "/api";
const POLLING_INTERVAL_MS = 1000;
const LIVE_ID = 0;

const commentList = document.getElementById("comment-list");
const commentInput = document.getElementById("comment-input");
const commentSubmit = document.getElementById("comment-submit");

/**
 * コメント一覧を画面に描画する
 * @param {{id: number, content: string, created_at: string}[]} comments
 */
function renderComments(comments) {
  commentList.innerHTML = "";
  comments.reverse();
  for (const comment of comments) {
    const li = document.createElement("li");
    li.textContent = comment.content;
    commentList.appendChild(li);
  }
}

/** GET /api/comments を叩いて一覧を最新化する */
async function fetchComments() {
  try {
    const res = await fetch(`${API_BASE}/comments?live=${LIVE_ID}`);
    if (!res.ok) {
      return;
    }
    const comments = await res.json();
    renderComments(comments);
  } catch (error) {
    console.error("コメントの取得に失敗しました", error);
  }
}

/** POST /api/comments でコメントを投稿する */
async function submitComment() {
  const content = commentInput.value.trim();
  if (!content) {
    return;
  }

  try {
    const res = await fetch(`${API_BASE}/comments`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ content, live: LIVE_ID }),
    });
    if (!res.ok) {
      return;
    }
    commentInput.value = "";
    await fetchComments();
  } catch (error) {
    console.error("コメントの送信に失敗しました", error);
  }
}

commentSubmit.addEventListener("click", submitComment);

// 1秒おきにポーリングしてコメント一覧を更新する
fetchComments();
setInterval(fetchComments, POLLING_INTERVAL_MS);
