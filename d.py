from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from webdriver_manager.chrome import ChromeDriverManager
import time
import traceback
import os
import shutil

print("="*60)
print("CHAIR GAME BOT - 1MS LATENCY")
print("="*60)

# Paths
main_profile = r"C:\Users\vinay\AppData\Local\Google\Chrome\User Data"
temp_profile = os.path.join(os.getcwd(), "chrome_game_profile")

# Copy login data
print("\n1. Copying your Google login data...")

if not os.path.exists(temp_profile):
    os.makedirs(temp_profile)
    os.makedirs(os.path.join(temp_profile, "Default"))

login_files = [
    'Cookies', 'Cookies-journal', 'Login Data', 'Login Data-journal',
    'Web Data', 'Web Data-journal', 'Preferences', 'Network', 'Sync Data'
]

source_default = os.path.join(main_profile, "Default")
dest_default = os.path.join(temp_profile, "Default")

copied_count = 0
for filename in login_files:
    src = os.path.join(source_default, filename)
    dst = os.path.join(dest_default, filename)
    
    if os.path.exists(src):
        try:
            if os.path.isfile(src):
                shutil.copy2(src, dst)
                copied_count += 1
            elif os.path.isdir(src):
                if os.path.exists(dst):
                    shutil.rmtree(dst)
                shutil.copytree(src, dst)
                copied_count += 1
        except:
            pass

try:
    local_state_src = os.path.join(main_profile, "Local State")
    local_state_dst = os.path.join(temp_profile, "Local State")
    if os.path.exists(local_state_src):
        shutil.copy2(local_state_src, local_state_dst)
except:
    pass

print(f"✓ Copied {copied_count} files")

# Chrome options
chrome_options = Options()
chrome_options.add_argument(f"--user-data-dir={temp_profile}")
chrome_options.add_argument('--no-sandbox')
chrome_options.add_argument('--disable-dev-shm-usage')
chrome_options.add_argument('--disable-gpu')
chrome_options.add_argument('--remote-debugging-port=9222')
chrome_options.add_argument('--start-maximized')
chrome_options.add_argument('--disable-blink-features=AutomationControlled')
chrome_options.page_load_strategy = 'eager'
chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
chrome_options.add_experimental_option('useAutomationExtension', False)
prefs = {"credentials_enable_service": False, "profile.password_manager_enabled": False}
chrome_options.add_experimental_option("prefs", prefs)

print("\n2. Initializing Chrome...")

try:
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=chrome_options)
    driver.set_page_load_timeout(45)
    driver.implicitly_wait(10)
    
    print("✓ Chrome opened!")
    
    print("\n3. Loading game...")
    try:
        driver.get("https://chair-game-a74f2.web.app/")
        print("✓ Website loaded!")
    except TimeoutException:
        driver.execute_script("window.stop();")
    
    time.sleep(3)
    
    if "sign in" in driver.page_source.lower() or "accounts.google" in driver.current_url:
        print("\n⚠️  Please sign in")
        input("Press ENTER after signing in...")
        time.sleep(2)
    else:
        print("✓ Logged in!")
    
    print("\n4. Finding game elements...")
    
    for attempt in range(5):
        try:
            wait = WebDriverWait(driver, 10)
            character = wait.until(EC.presence_of_element_located((By.ID, "character")))
            chair_zone = wait.until(EC.presence_of_element_located((By.ID, "chair-zone")))
            print("✓ Game elements found!")
            break
        except:
            if attempt == 4:
                input("\nPress ENTER when ready...")
                character = driver.find_element(By.ID, "character")
                chair_zone = driver.find_element(By.ID, "chair-zone")
            else:
                print(f"   Attempt {attempt + 1}/5...")
                time.sleep(3)
    
    print("\n5. Injecting 1MS LATENCY protection...")
    
    # Ultra-fast JavaScript loop with requestAnimationFrame
    protection_script = """
    (function() {
        const character = document.getElementById('character');
        const chairZone = document.getElementById('chair-zone');
        const chairInGame = document.getElementById('chair-in-game');
        
        if (!character || !chairZone || !chairInGame) {
            console.error('Required elements not found');
            return false;
        }
        
        console.log('⚡ 1MS LATENCY MODE');
        
        function getStyleValue(styleStr, property) {
            const match = styleStr.match(new RegExp(property + ':\\\\s*([-\\\\d.]+)px'));
            return match ? parseFloat(match[1]) : 0;
        }
        
        function getTranslate(styleStr) {
            const match = styleStr.match(/translate\\(([\\d.]+)px,\\s*([\\d.]+)px\\)/);
            return match ? {x: parseFloat(match[1]), y: parseFloat(match[2])} : {x: 0, y: 0};
        }
        
        function getAbsoluteChairPosition() {
            const parentStyle = chairInGame.getAttribute('style') || '';
            const translate = getTranslate(parentStyle);
            
            const chairStyle = chairZone.getAttribute('style') || '';
            const chairLeft = getStyleValue(chairStyle, 'left');
            const chairTop = getStyleValue(chairStyle, 'top');
            const chairWidth = getStyleValue(chairStyle, 'width');
            const chairHeight = getStyleValue(chairStyle, 'height');
            
            const absoluteLeft = translate.x + chairLeft;
            const absoluteTop = translate.y + chairTop;
            
            const charRect = character.getBoundingClientRect();
            const charWidth = charRect.width;
            const charHeight = charRect.height;
            
            return {
                minX: absoluteLeft,
                maxX: absoluteLeft + chairWidth - charWidth,
                minY: absoluteTop,
                maxY: absoluteTop + chairHeight - charHeight
            };
        }
        
        // ULTRA-FAST LOOP using requestAnimationFrame (60fps+ guaranteed)
        let isRunning = false;
        let frameCount = 0;
        
        function ultraFastCheck() {
            if (!isRunning) return;
            
            // Read current character position
            const style = character.getAttribute('style') || '';
            const left = getStyleValue(style, 'left');
            const top = getStyleValue(style, 'top');
            
            // Get fresh boundaries
            const bounds = getAbsoluteChairPosition();
            
            // Constrain
            const constrainedLeft = Math.max(bounds.minX, Math.min(bounds.maxX, left));
            const constrainedTop = Math.max(bounds.minY, Math.min(bounds.maxY, top));
            
            // Only update if outside (minimal DOM writes)
            if (Math.abs(left - constrainedLeft) > 0.5 || Math.abs(top - constrainedTop) > 0.5) {
                character.style.left = constrainedLeft + 'px';
                character.style.top = constrainedTop + 'px';
            }
            
            frameCount++;
            
            // Continue loop
            requestAnimationFrame(ultraFastCheck);
        }
        
        // MOUSE HOLD SIMULATION
        let mouseHoldActive = false;
        let mouseInterval = null;
        
        window.startMouseHold = function() {
            if (mouseHoldActive) return;
            mouseHoldActive = true;
            
            const rect = character.getBoundingClientRect();
            const mouseDownEvent = new MouseEvent('mousedown', {
                bubbles: true,
                cancelable: true,
                view: window,
                clientX: rect.left + rect.width / 2,
                clientY: rect.top + rect.height / 2,
                button: 0,
                buttons: 1
            });
            
            character.dispatchEvent(mouseDownEvent);
            console.log('🖱️ Mouse down');
            
            // High-frequency mousemove
            mouseInterval = setInterval(function() {
                const rect = character.getBoundingClientRect();
                const mouseMoveEvent = new MouseEvent('mousemove', {
                    bubbles: true,
                    cancelable: true,
                    view: window,
                    clientX: rect.left + rect.width / 2,
                    clientY: rect.top + rect.height / 2,
                    button: 0,
                    buttons: 1
                });
                document.dispatchEvent(mouseMoveEvent);
            }, 1);  // 1ms interval!
        };
        
        window.stopMouseHold = function() {
            if (!mouseHoldActive) return;
            mouseHoldActive = false;
            
            if (mouseInterval) {
                clearInterval(mouseInterval);
                mouseInterval = null;
            }
            
            const rect = character.getBoundingClientRect();
            const mouseUpEvent = new MouseEvent('mouseup', {
                bubbles: true,
                cancelable: true,
                view: window,
                clientX: rect.left + rect.width / 2,
                clientY: rect.top + rect.height / 2,
                button: 0,
                buttons: 0
            });
            document.dispatchEvent(mouseUpEvent);
            console.log('🖱️ Mouse up');
        };
        
        // AUTO MOVE
        window.startAutoMove = function() {
            if (window.autoMoveInterval) clearInterval(window.autoMoveInterval);
            
            window.startMouseHold();
            
            window.autoMoveInterval = setInterval(function() {
                const bounds = getAbsoluteChairPosition();
                const margin = 5;
                const x = Math.random() * (bounds.maxX - bounds.minX - 2*margin) + bounds.minX + margin;
                const y = Math.random() * (bounds.maxY - bounds.minY - 2*margin) + bounds.minY + margin;
                
                character.style.left = x + 'px';
                character.style.top = y + 'px';
            }, 2000);
        };
        
        window.stopAutoMove = function() {
            if (window.autoMoveInterval) {
                clearInterval(window.autoMoveInterval);
            }
            window.stopMouseHold();
        };
        
        // Start ultra-fast protection loop
        window.startProtection = function() {
            if (isRunning) return;
            isRunning = true;
            frameCount = 0;
            requestAnimationFrame(ultraFastCheck);
            console.log('⚡ Ultra-fast protection started');
        };
        
        window.stopProtection = function() {
            isRunning = false;
            console.log('Protection stopped. Frames:', frameCount);
        };
        
        window.getStats = function() {
            return {
                isRunning: isRunning,
                frameCount: frameCount,
                fps: frameCount / (performance.now() / 1000)
            };
        };
        
        window.getPosition = function() {
            const style = character.getAttribute('style') || '';
            return {
                x: getStyleValue(style, 'left'),
                y: getStyleValue(style, 'top')
            };
        };
        
        window.getBounds = function() {
            return getAbsoluteChairPosition();
        };
        
        // Auto-start protection
        window.startProtection();
        
        console.log('✅ 1MS protection ready!');
        window.characterControl = {active: true};
        return true;
    })();
    """
    
    driver.execute_script(protection_script)
    time.sleep(0.3)
    
    if driver.execute_script("return window.characterControl ? true : false;"):
        print("✓ 1MS latency protection active!")
        
        stats = driver.execute_script("return window.getStats();")
        print(f"   Protection loop running at ~{stats['fps']:.0f} fps")
    
    print("\n" + "="*60)
    print("⚡ ULTRA-FAST MODE ACTIVE (1MS)")
    print("="*60)
    print("Protection runs in browser at 60+ fps")
    print("Mouse events sent every 1ms")
    print("Choose mode:")
    print("1. Auto-move")
    print("2. Monitor only")
    print("="*60)
    
    choice = input("\nEnter 1 or 2 (ENTER=auto): ").strip()
    
    if choice == "2":
        print("\n✓ Monitor mode - protection runs at 60+ fps!")
        print("Press Ctrl+C to stop\n")
        
        iteration = 0
        while True:
            try:
                stats = driver.execute_script("return window.getStats();")
                pos = driver.execute_script("return window.getPosition();")
                bounds = driver.execute_script("return window.getBounds();")
                
                if iteration % 100 == 0:  # Print every 100 iterations
                    print(f"⚡ FPS: {stats['fps']:.1f} | Frames: {stats['frameCount']} | " +
                          f"Char({pos['x']:.1f},{pos['y']:.1f}) | " +
                          f"Chair({bounds['minX']:.0f}-{bounds['maxX']:.0f})")
                
                iteration += 1
                time.sleep(0.1)  # Python monitoring every 100ms
            except KeyboardInterrupt:
                break
    
    else:
        print("\n✓ Auto-move with 1ms mouse hold!")
        print("Press Ctrl+C to stop\n")
        
        driver.execute_script("window.startAutoMove();")
        print("🖱️ Mouse events: 1ms interval")
        print("⚡ Protection: 60+ fps\n")
        
        iteration = 0
        while True:
            try:
                stats = driver.execute_script("return window.getStats();")
                pos = driver.execute_script("return window.getPosition();")
                
                print(f"🪑 #{iteration}: FPS:{stats['fps']:.1f} | Frames:{stats['frameCount']} | " +
                      f"Pos({pos['x']:.1f},{pos['y']:.1f}) | 🖱️ 1ms ✓")
                
                iteration += 1
                time.sleep(2)
                
            except KeyboardInterrupt:
                driver.execute_script("window.stopAutoMove();")
                break
            except Exception as e:
                print(f"Error: {e}")
                time.sleep(1)

except KeyboardInterrupt:
    print("\n\n✓ Stopped")
    try:
        driver.execute_script("window.stopAutoMove(); window.stopProtection();")
    except:
        pass
    
except Exception as e:
    print(f"\n\n❌ ERROR: {e}")
    traceback.print_exc()
    
finally:
    print("\nClosing...")
    try:
        driver.quit()
    except:
        pass
    print("Done.")
