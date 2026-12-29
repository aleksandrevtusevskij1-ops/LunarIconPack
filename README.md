# Lunar Icon Pack

Android icon-pack project extracted from the `icons` resource inside the supplied `Lunar.mtz` theme.

- 340 PNG app icons copied into `app/src/main/res/drawable-nodpi/`
- Launcher mappings in `app/src/main/res/xml/appfilter.xml`
- GitHub Actions workflow builds a debug APK and uploads it as an artifact.

## Build with GitHub Actions
1. Create a GitHub repository and upload/push all files from this project.
2. Open **Actions** and run **Build Icon Pack APK** (or push to `main`).
3. Open the successful workflow run, download the `Lunar-Icon-Pack-APK` artifact, and extract `app-debug.apk`.

## Termux upload (GitHub token)
Never paste your GitHub token into chat or commit it to the repository. Create a repository on GitHub, then in Termux:

```sh
pkg update
pkg install git gh
gh auth login
```

Choose GitHub.com, HTTPS, and authenticate using the browser/device flow. Then from the extracted project directory:

```sh
git init
git add .
git commit -m "Initial Lunar icon pack project"
git branch -M main
gh repo create lunar-icon-pack --public --source=. --remote=origin --push
```

If you already created the repository, use its URL as the remote instead of `gh repo create`.

## Important compatibility note
The source MTZ contains 340 PNG icons. `appfilter.xml` uses package-name-based component placeholders because the MTZ does not include each app's exact launcher activity class. Some launchers may need component mappings adjusted for exact app matching. The project is a starting icon-pack APK, not a guarantee of automatic support in every launcher.
