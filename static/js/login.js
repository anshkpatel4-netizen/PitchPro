import {
  auth,
  signInWithEmailAndPassword,
  provider,
  signInWithPopup,
  signInWithRedirect,
  getRedirectResult,
  setDoc,
  updateDoc,
  getDoc, 
  doc,
  db,
} from "./firebase.js?v=auth-fix";

async function saveGoogleProfile(user, role) {
  const ref = doc(db, "users", user.uid);
  const snap = await getDoc(ref);

  if (!snap.exists()) {
    await setDoc(ref, {
      firstName: "Pitch",
      lastName: "Pro",
      dob: "",
      program: "beginner",
      email: user.email,
      position: "Striker",
      foot_type: "ambipedal",
      xp: 0,
      level: 1,
      sessionsCompleted: 0,
      role,
    });
  } else {
    await updateDoc(ref, { role });
  }
}

getRedirectResult(auth).then(async (result) => {
  if (!result?.user) return;
  const role = localStorage.getItem("pitchpro-google-role") || "player";
  localStorage.removeItem("pitchpro-google-role");
  await saveGoogleProfile(result.user, role);
  window.location.href = "dashboard.html";
}).catch((error) => {
  alert(error.message);
});

document.getElementById("loginBtn").addEventListener("click", async () => {

  const email = document.getElementById("email").value;
  const password = document.getElementById("password").value;
  const role = document.getElementById("role").value;


  try {

    const credential = await signInWithEmailAndPassword(
      auth,
      email,
      password
    );

    await setDoc(doc(db, "users", credential.user.uid), { role }, { merge: true });

    window.location.href = "dashboard.html";

  } catch (error) {

    alert(error.message);

  }

});

document.getElementById("google-btn").addEventListener("click", async () => {

  const email = document.getElementById("email").value;
  const password = document.getElementById("password").value;
  const role = document.getElementById("role").value;


  try {
  
    const result = await signInWithPopup(
      auth,
      provider,
    );

    await saveGoogleProfile(result.user, role);

    window.location.href = "dashboard.html";

  } catch (error) {
    if (["auth/popup-blocked", "auth/popup-closed-by-user", "auth/cancelled-popup-request"].includes(error.code)) {
      localStorage.setItem("pitchpro-google-role", role);
      await signInWithRedirect(auth, provider);
      return;
    }
    alert(error.message);

  }

});
