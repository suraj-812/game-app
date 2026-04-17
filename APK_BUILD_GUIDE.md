# LevelUp Learning - Mobile App APK Build Guide

## 🎮 App Overview

You now have a **fully functional React Native mobile app** converted from your MERN web project!

### What's Been Built

✅ **Authentication System**
- Login/Register screens with JWT authentication
- Secure token storage with AsyncStorage
- Auto-login on app restart
- Protected routes

✅ **Dashboard**
- RPG-style hero dashboard
- Real-time XP, Coins, Stamina, Streak display
- Level progression with progress bar
- Skill paths overview (Web Dev, DSA, Math, Agentic AI)
- Earned badges display

✅ **Backend API (FastAPI)**
- MongoDB database setup
- User authentication endpoints
- JWT token generation
- Energy refill system
- Badge engine
- XP calculation system

✅ **Navigation**
- Tab-based navigation (Dashboard, Quests, Battle, Profile)
- Stack navigation for auth flows
- Protected routes with auto-redirect

✅ **State Management**
- Zustand for global state
- Axios API client with interceptors
- Automatic token injection

---

## 🚀 How to Test the App

### 1. **Test on Web** (Easiest)
The Expo app is already running! Open your preview URL in a browser.

### 2. **Test on Physical Device** (Expo Go)

1. Install **Expo Go** app:
   - iOS: [App Store](https://apps.apple.com/app/expo-go/id982107779)
   - Android: [Play Store](https://play.google.com/store/apps/details?id=host.exp.exponent)

2. Scan QR code from Expo terminal or use tunnel URL

3. Test credentials:
   - **Username**: testuser
   - **Password**: test123

### 3. **Test on Emulator**

**Android Studio Emulator:**
```bash
npx expo run:android
```

**iOS Simulator (Mac only):**
```bash
npx expo run:ios
```

---

## 📦 Building APK for Android

### Method 1: Expo Application Services (EAS) - **Recommended**

#### Step 1: Install EAS CLI
```bash
cd /app/frontend
npm install -g eas-cli
```

#### Step 2: Login to Expo
```bash
eas login
```

#### Step 3: Configure EAS Build
```bash
eas build:configure
```

#### Step 4: Build APK
```bash
# For development APK (no Play Store)
eas build --platform android --profile preview

# For production APK
eas build --platform android --profile production
```

#### Step 5: Download APK
Once the build completes, you'll get a download link for the APK file.

---

### Method 2: Local Build with Expo (No Expo Account)

#### Step 1: Install Android Development Tools
You need Android Studio and SDK installed.

#### Step 2: Create Development Build
```bash
cd /app/frontend
npx expo prebuild
npx expo run:android
```

#### Step 3: Generate APK Manually
```bash
cd android
./gradlew assembleRelease
```

APK will be at: `android/app/build/outputs/apk/release/app-release.apk`

---

### Method 3: Using Android Studio

1. Open the `android/` folder in Android Studio
2. Build > Generate Signed Bundle / APK
3. Follow wizard to create keystore and sign APK
4. APK will be generated in `android/app/build/outputs/apk/`

---

## 🏛️ App Architecture

### Frontend Structure
```
frontend/
├── app/
│   ├── (auth)/          # Authentication screens
│   │   ├── login.tsx
│   │   └── register.tsx
│   ├── (tabs)/          # Main app screens
│   │   ├── index.tsx     # Dashboard
│   │   ├── quests.tsx
│   │   ├── battle.tsx
│   │   └── profile.tsx
│   └── index.tsx        # Root layout
├── components/        # Reusable components
├── services/          # API client
├── store/             # Zustand state management
└── constants/         # App constants
```

### Backend Structure
```
backend/
├── routes/            # API endpoints
│   ├── auth.py
│   ├── quests.py
│   ├── battles.py
│   └── friends.py
├── models/            # MongoDB schemas
├── utils/             # Helper functions
└── server.py          # FastAPI app
```

---

## 📱 App Features

### ✅ Currently Working
- User registration and login
- Dashboard with live stats
- Profile management
- Logout functionality
- Tab navigation
- Responsive UI for mobile
- Token-based authentication

### 🚧 Coming Next (Ready to Implement)
- Quest system with quiz interface
- Real-time 1v1 battles (WebSocket)
- Friend system with notifications
- Leaderboard
- AI tutor integration (Gemini)
- Dynamic quiz generation
- Avatar picker
- Energy refill with coins
- Badge unlocking system

---

## 🔧 Customization Guide

### Change App Name
Edit `/app/frontend/app.json`:
```json
{
  "expo": {
    "name": "Your App Name",
    "slug": "your-app-slug"
  }
}
```

### Change App Icon
1. Replace `/app/frontend/assets/icon.png` (1024x1024px)
2. Rebuild app

### Change Splash Screen
1. Replace `/app/frontend/assets/splash.png`
2. Update colors in `app.json`

### Change Colors
Edit colors in your screen files:
- Primary: `#7c3aed` (purple)
- Background: `#0a0a20` (dark blue)
- Cards: `#1a1a40`

---

## ⚡ Next Steps

1. **Test the current app** - Login and explore dashboard
2. **Provide feedback** - What features should we implement first?
3. **Build remaining features**:
   - Quest system
   - Battle arena
   - AI tutor
   - Friends & social

---

## 📚 Additional Resources

- [Expo Documentation](https://docs.expo.dev/)
- [React Native Docs](https://reactnative.dev/docs/getting-started)
- [EAS Build Guide](https://docs.expo.dev/build/introduction/)
- [App Store Submission](https://docs.expo.dev/submit/introduction/)

---

## 🐛 Troubleshooting

### App won't load?
```bash
# Clear cache and restart
cd /app/frontend
npx expo start -c
```

### Backend not connecting?
- Check API URL in `.env`
- Ensure backend is running: `curl http://localhost:8001/health`

### Build failing?
- Update packages: `yarn upgrade`
- Clear node_modules: `rm -rf node_modules && yarn install`

---

**Your gamified learning mobile app is ready! 🎉**