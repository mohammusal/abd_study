# Set Up VS Code

Do this one time. It takes about 45 minutes. After each step there is a **check**. If the check is right, go on.

You need three things:

| Thing | What it does |
| --- | --- |
| **VS Code** | You write code here. You have it. |
| **g++** | It is the **compiler**. It turns code into a program. |
| **Git** | It copies the lab files to your laptop. |

## 1. Install the tools

<figure class="lab-media">
  <video class="lab-video" controls muted playsinline preload="metadata"
         poster="../../assets/start/install-poster.png"
         aria-label="Video: install the two tools in PowerShell, then check the three version numbers">
    <source src="../../assets/start/install.mp4" type="video/mp4">
  </video>
</figure>

1. Press the ++win++ key. Type `powershell`. Press ++enter++. A dark window opens.
2. Copy this line. Paste it with ++ctrl+v++. Press ++enter++.

    ```powershell
    winget install -e --id BrechtSanders.WinLibs.POSIX.UCRT
    ```

3. If it asks a question, type `Y` and press ++enter++. Wait until it says **Successfully installed**. This can take 5 minutes.
4. Do the same with this line:

    ```powershell
    winget install -e --id Git.Git
    ```

5. **Close** every dark window. Close VS Code too, if it is open. Old windows do not know the new tools.

!!! success "Check"
    Open PowerShell again **from the Start menu**. Type each line and press ++enter++.

    ```powershell
    g++ --version
    gdb --version
    git --version
    ```

    Each one must show a version number.

## 2. Get the lab files

<figure class="lab-media">
  <video class="lab-video" controls muted playsinline preload="metadata"
         poster="../../assets/start/clone-poster.png"
         aria-label="Video: make a folder, copy the lab files with git clone, and open them in VS Code">
    <source src="../../assets/start/clone.mp4" type="video/mp4">
  </video>
</figure>

In PowerShell, type these lines one by one:

```powershell
mkdir C:\cpp
cd C:\cpp
git clone https://github.com/mohammusal/abd_study.git
code abd_study\labs
```

VS Code opens the `labs` folder.

- It asks you to sign in? Click **Continue without Signing In**.
- It asks if you trust the authors? Click the button that says **Trust** or **Yes**.

!!! success "Check"
    On the left you see the folder `01_loops`.

??? note "Git does not work? Use the ZIP"
    1. Open [the project page](https://github.com/mohammusal/abd_study).
    2. Click the green **Code** button. Click **Download ZIP**.
    3. Right-click the ZIP file. Click **Extract All**.
    4. Move the new folder to `C:\cpp`.
    5. In VS Code, click **File**, then **Open Folder**. Choose the `labs` folder inside.

## 3. Add the C++ extension

An **extension** adds something new to VS Code.

1. Press ++ctrl+shift+x++. Type `C/C++`.
2. Find the one named **C/C++** from **Microsoft**. Click **Install**.
3. VS Code also offers an "Extension Pack"? You do not need it. Close the message.

!!! success "Check"
    The button now says **Uninstall** or shows a small wheel.

## 4. Run your first program

<figure class="lab-media">
  <video class="lab-video" controls muted playsinline preload="metadata"
         poster="../../assets/start/run-poster.png"
         aria-label="Video: open 01_while.cpp, press F5, and find the output under the blue text">
    <source src="../../assets/start/run.mp4" type="video/mp4">
  </video>
</figure>

1. On the left, open `01_loops`, then `01_while.cpp`.
2. Press ++f5++. It asks about trust? Click **Trust Folder & Continue**.
3. Wait. The first time is slow. It can take two minutes.

!!! success "Check"
    At the bottom, in **Terminal**, look under the long blue text. You see `1 3 5 end 7`.

The blue text is from VS Code. It is not your program. You can ignore it.

## 5. Watch it step by step

The **debugger** runs the code slowly, one line at a time.

<figure class="lab-media">
  <video class="lab-video" controls muted playsinline preload="metadata"
         poster="../../assets/start/debug-poster.png"
         aria-label="Video: add a red dot, press F5, then press F10 and watch i change from 1 to 3">
    <source src="../../assets/start/debug.mp4" type="video/mp4">
  </video>
</figure>

1. Click to the left of line number **9**. A **red dot** appears. The program will stop there.
2. Press ++f5++. The yellow line is the line that runs **next**.
3. Look at `i` on the left, under **Variables**.
4. Press ++f10++ to do one line. Watch `i` change.
5. Press ++shift+f5++ to stop.

!!! success "Check"
    `i` changes from 1 to 3 when the yellow line leaves line 10.

This is the same as your trace table. The computer fills it in for you.

## Get new files later

New topics come later. To get them, open PowerShell:

```powershell
cd C:\cpp\abd_study
git pull
```

Your changed files stay as they are. If you want to play with a file, make a copy first. Name it `my_01_while.cpp`.

## If something goes wrong

| You see | Do this |
| --- | --- |
| `g++ is not recognized` | Close VS Code and PowerShell. Open them again. If it is still there, restart the laptop. |
| `winget is not recognized` | Open the Microsoft Store. Update **App Installer**. |
| `git pull` says your changes would be overwritten | Copy your changed files to new names. Type `git stash`. It puts your changes in a safe place. Then type `git pull`. |
| The program does not start with ++f5++ | Is a `.cpp` file open? Click inside it. Press ++f5++ again. |
| "Permission denied" when you build | The old program is still running. Press ++shift+f5++. |
| It never stops | Press ++shift+f5++. |

No luck? The lessons work without VS Code. Do them on paper and ask for help later.
