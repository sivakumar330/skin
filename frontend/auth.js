// auth.js
import { initializeApp } from "https://www.gstatic.com/firebasejs/10.7.1/firebase-app.js";
import {
  getAuth,
  onAuthStateChanged,
  signInWithEmailAndPassword,
  createUserWithEmailAndPassword,
  sendPasswordResetEmail,
  updateProfile,
  signOut,
} from "https://www.gstatic.com/firebasejs/10.7.1/firebase-auth.js";

// 🔥 Firebase config
const firebaseConfig = {
  apiKey: "AIzaSyDXgCl6h1gIi1NLj7dpviZ-3wSBPrK0YyA",
  authDomain: "skin-care-e40cf.firebaseapp.com",
  projectId: "skin-care-e40cf",
};

const app = initializeApp(firebaseConfig);
const auth = getAuth(app);

/* =====================================================
AUTH CHECK (AUTO REDIRECT)
===================================================== */
window.checkAuth = function (isProtectedPage) {
  onAuthStateChanged(auth, (user) => {
    if (isProtectedPage) {
      // 🔒 skin.html
      if (!user) {
        window.location.replace("index.html");
      } else {
        // show username in navbar
        const userNameEl = document.getElementById("userName");
        const loginBtn = document.getElementById("loginBtn");
        const userBtn = document.getElementById("userBtn");
        const logoutBtn = document.getElementById("logoutBtn");

        if (userNameEl) {
          userNameEl.innerText = user.displayName || "User";
        }
        if (loginBtn) loginBtn.style.display = "none";
        if (userBtn) userBtn.style.display = "inline-flex";
        if (logoutBtn) logoutBtn.style.display = "inline-flex";
      }
    } else {
      // 🔓 index.html (login page)
      if (user) {
        window.location.replace("skin.html");
      }
    }
  });
};

/* =====================================================
LOGIN
===================================================== */
window.login = function () {
  const email = document.getElementById("email").value;
  const password = document.getElementById("password").value;

  signInWithEmailAndPassword(auth, email, password)
    .then(() => {
      window.location.replace("skin.html");
    })
    .catch((err) => alert(err.message));
};

/* =====================================================
SIGNUP
===================================================== */
window.signup = async function () {
  const email = document.getElementById("email").value.trim();
  const password = document.getElementById("password").value.trim();
  const username = document.getElementById("username").value.trim();

  if (!email || !password || !username) {
    alert("All fields required");
    return;
  }

  try {
    const cred = await createUserWithEmailAndPassword(auth, email, password);

    // 🔥 SAVE NAME LOCALLY (MAIN FIX)
    localStorage.setItem("displayName", username);

    // 🔄 Update profile (non-blocking)
    updateProfile(cred.user, { displayName: username }).catch(() =>
      console.warn("displayName update delayed")
    );

    window.location.replace("skin.html");
  } catch (e) {
    alert(e.message);
  }
};

/* =====================================================
RESET PASSWORD
===================================================== */
window.resetPassword = function () {
  const email = document.getElementById("email").value;
  if (!email) {
    alert("Enter email first");
    return;
  }

  sendPasswordResetEmail(auth, email)
    .then(() => alert("Password reset email sent"))
    .catch((err) => alert(err.message));
};

/* =====================================================
LOGOUT
===================================================== */
window.logout = function () {
  signOut(auth).then(() => {
    window.location.replace("index.html");
  });
};
import {
  GoogleAuthProvider,
  signInWithPopup,
} from "https://www.gstatic.com/firebasejs/10.7.1/firebase-auth.js";

const provider = new GoogleAuthProvider();

/* =========================
GOOGLE SIGN IN
========================= */
window.googleLogin = function () {
  signInWithPopup(auth, provider)
    .then((result) => {
      // Success
      window.location.href = "skin.html";
    })
    .catch((error) => {
      alert(error.message);
    });
};
