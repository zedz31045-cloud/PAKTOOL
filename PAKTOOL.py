import time
import sys
import os
import signal
from datetime import datetime
class PremiumTimeLimiter:
  __doc__ = '''
Premium Time Limiter - Strict Time Enforcement
'''
  def __init__(self,max_minutes=50):
    '''
Initialize time limiter

Args:
    max_minutes: Maximum allowed runtime in minutes
'''
    self.max_minutes = max_minutes
    self.max_seconds = max_minutes*60
    self.start_time = time.time()
    self.end_time = self.start_time+self.max_seconds
    try:
      signal.signal(signal.SIGALRM,self.timeout_handler)
      signal.alarm(self.max_seconds)
    except:
      pass
    
    self.show_startup_info()

  def show_startup_info(self):
    '''Show premium startup information'''
    
    print('\n════════════════════════════════════════════════════════════')
    print('⏰ PREMIUM TIME LIMITER ACTIVATED')
    print('════════════════════════════════════════════════════════════')
    print(f'''⏱️  Maximum Runtime: {self.max_minutes} minutes''')
    print(f'''🕐 Started at: {datetime.fromtimestamp(self.start_time).strftime('%Y-%m-%d %H:%M:%S')}''')
    print(f'''🕐 Will auto-exit at: {datetime.fromtimestamp(self.end_time).strftime('%Y-%m-%d %H:%M:%S')}''')
    print('════════════════════════════════════════════════════════════')
    print()
    time.sleep(0.15)
  def timeout_handler(self,signum,frame):
    '''Handle timeout signal (Unix/Linux only)'''
    self.show_exit_message()
    os._exit(1)

  def check_time(self):
    '''
Check current time and enforce limit

Returns:
    bool: True if time remains, False if time is up
'''
    current_time = time.time()
    if current_time >= self.end_time:
      self.show_exit_message()
      os._exit(1)

    return True

  def show_exit_message(self):
    '''Show premium exit message'''
    print('\n════════════════════════════════════════════════════════════')
    print('⏰ TIME LIMIT EXCEEDED!')
    print('════════════════════════════════════════════════════════════')
    print('🚫 Access terminated - Maximum runtime reached')
    print(f'''⏱️  Runtime: {self.max_minutes} minutes completed''')
    print('🔒 Script is now force exiting...')
    print('════════════════════════════════════════════════════════════')
    time.sleep(2)

  def get_remaining_time(self):
    '''Get remaining time in seconds'''
    current_time = time.time()
    remaining = self.end_time-current_time
    return max(0,remaining)

time_limiter = PremiumTimeLimiter()
def check_time_limit():
  '''Check if time limit has been exceeded'''
  return time_limiter.check_time()

def get_remaining_time():
  '''Get remaining time in seconds'''
  return time_limiter.get_remaining_time()
# ========= AUTO KEY SYSTEM (SECURE + AUTO LOGIN) =========
import json
import base64
import hashlib
import platform
from pathlib import Path
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad

# 👻 hidden file (auto created)
KEY_FILE = Path.home() / ".sys_cache.json"

# 🔑 device-based secret
def get_device_secret():
    system_info = f"{platform.node()}-{platform.system()}-{platform.processor()}"
    return hashlib.sha256(system_info.encode()).digest()

def encrypt_key(key: str) -> str:
    secret = get_device_secret()
    cipher = AES.new(secret[:16], AES.MODE_CBC)

    ct_bytes = cipher.encrypt(pad(key.encode(), AES.block_size))
    return base64.b64encode(cipher.iv + ct_bytes).decode()

def decrypt_key(enc_key: str) -> str:
    try:
        raw = base64.b64decode(enc_key)
        secret = get_device_secret()

        iv = raw[:16]
        ct = raw[16:]

        cipher = AES.new(secret[:16], AES.MODE_CBC, iv)
        return unpad(cipher.decrypt(ct), AES.block_size).decode()
    except:
        return ""

def load_saved_key():
    if KEY_FILE.exists():
        try:
            data = json.loads(KEY_FILE.read_text())
            return decrypt_key(data.get("key", ""))
        except:
            return ""
    return ""

def save_key(key):
    try:
        enc = encrypt_key(key.strip())
        KEY_FILE.write_text(json.dumps({"key": enc}))
    except:
        pass

def delete_key():
    if KEY_FILE.exists():
        KEY_FILE.unlink()
# ========================================================
import requests
import hashlib
import platform
import uuid
import os
import time
import sys
from datetime import datetime
try:
  from colorama import init, Fore, Back, Style
  init(autoreset=True)
  COLORAMA_AVAILABLE = True
except ImportError:
  COLORAMA_AVAILABLE = False
  class Fore:
    WHITE = (CYAN := (MAGENTA := (BLUE := (YELLOW := (GREEN := (RED := ''))))))

  class Back:
    WHITE = (CYAN := (MAGENTA := (BLUE := (YELLOW := (GREEN := (RED := (BLACK := '')))))))

  class Style:
    RESET_ALL = (NORMAL := (DIM := (BRIGHT := '')))

try:
  import pyfiglet
  PYFIGLET_AVAILABLE = True
except ImportError:
  PYFIGLET_AVAILABLE = False

# Define obfuscated constants
__CHAOS_PY_NULL_PTR_VALUE_ERR__ = 0
__CHAOS_PY_NO_FUNC_ERR__ = os.system
__CHAOS_PY_TEST_NOT_INIT_ERR__ = True

class PremiumLoginSystem:
  def __init__(self,server_url='https://srchub.pythonanywhere.com'):
    self.server_url = server_url
    self.device_id = self.get_device_id()
    self.is_logged_in = False
    self.user_key = ''

  def clear_screen(self):
    '''Clear terminal screen'''
    if os.name == 'nt':
      os.system('cls')
      return None
    else:
      __CHAOS_PY_NO_FUNC_ERR__('clear')
      return None

  def get_device_id(self):
    try:
      system_info = f'''{platform.node()}-{platform.system()}-{platform.processor()}'''
      return hashlib.sha256(system_info.encode()).hexdigest()[:20]
    except:
      pass

    return str(uuid.uuid4())[:20]

  def check_server(self):
    try:
      response = requests.get(f'''{self.server_url}/test''',timeout=10)
      return response.status_code == 200
    except:
      return False

  def print_colored(self,text,color='WHITE',style='NORMAL'):
    '''Print colored text with style'''
    if not COLORAMA_AVAILABLE:
      print(text)
      return None
    else:
      color_map = {'RED':Fore.RED,'GREEN':Fore.GREEN,'YELLOW':Fore.YELLOW,'BLUE':Fore.BLUE,'MAGENTA':Fore.MAGENTA,'CYAN':Fore.CYAN,'WHITE':Fore.WHITE}
      style_map = {'BRIGHT':Style.BRIGHT,'DIM':Style.DIM,'NORMAL':Style.NORMAL}
      color_code = color_map.get(color,Fore.WHITE)
      style_code = style_map.get(style,Style.NORMAL)
      print(f'''{style_code}{color_code}{text}{Style.RESET_ALL}''')
      return None

  def print_pyfiglet_box(self,text):
    '''Print pyfiglet text in a colorful box'''
    if PYFIGLET_AVAILABLE:
      try:
        ascii_banner = pyfiglet.figlet_format(text,font='slant')
        lines = ascii_banner.split('\n')
        max_len = max((len(line) for line in lines if line.strip()))
        width = max_len+6
        colors = [Fore.RED,Fore.GREEN,Fore.YELLOW,Fore.BLUE,Fore.MAGENTA,Fore.CYAN,Fore.WHITE]
        print(colors[0]+'╔'+'═'*(width-2)+'╗')
        for i,line in enumerate(lines):
          if line.strip():
            color_idx = i+1%len(colors)
            padding_left = width-len(line)-4//2
            padding_right = width-len(line)-padding_left-4
            print(colors[0]+'║ '+colors[color_idx]+' '*padding_left+line+' '*padding_right+colors[0]+' ║')

      except Exception as e:
        self.print_simple_banner(text)
        return None

      print(colors[0]+'╚'+'═'*(width-2)+'╝'+Style.RESET_ALL)
      return None
    else:
      self.print_simple_banner(text)
      return None

  def print_simple_banner(self,text):
    '''Print simple banner if pyfiglet is not available'''
    width = 60
    border_color = Fore.CYAN if COLORAMA_AVAILABLE else ''
    text_color = Fore.YELLOW if COLORAMA_AVAILABLE else ''
    print(border_color+'╔'+'═'*(width-2)+'╗')
    padding = width-len(text)-4//2
    print(border_color+'║ '+text_color+' '*padding+text+' '*(width-len(text)-padding-4)+border_color+' ║')
    print(border_color+'╚'+'═'*(width-2)+'╝'+Style.RESET_ALL)

  def print_section_header(self,title):
    '''Print section header'''
    width = 60
    print(Fore.CYAN+'   '+'─'*width)
    print(Fore.CYAN+'   '+f'''▶ {title}'''+' '*(width-len(title)-3))
    print(Fore.CYAN+'   '+'─'*width+Style.RESET_ALL)

  def show_loading(self,message):
    '''Show premium loading effect'''
    print()
    print(Fore.CYAN+'   '+'⏳ '+message+'...'+Style.RESET_ALL)
    time.sleep(0.16)
    print(Fore.GREEN+'   '+'✅ '+message+' Complete!'+Style.RESET_ALL)
    print()

  def validate_key(self,key):
    data = {'key':key.strip(),'device_id':self.device_id}
    try:
      self.show_loading('Verifying License')
      self.show_loading('Checking Authorization')
      self.show_loading('Finalizing Access')
      response = requests.post(f'''{self.server_url}/user/login''',json=data,timeout=10)
      result = response.json()
      if result.get('success',False):
        return (True,'✨ Access Granted Successfully!')
      else:
        message = result.get('message','').lower()
        if 'invalid' in message:
          return (False,'❌ Invalid License Key')
        else:
          if 'disabled' in message or 'disable' in message:
            return (False,'🔒 License Disabled')
          else:
            if 'expired' in message:
              return (False,'📅 License Expired')
            else:
              if 'device' in message:
                if 'limit' in message:
                  return (False,'📱 Device Limit Exceeded')
                else:
                  return (False,f'''⚠️  {result.get('message','Unknown Error')}''')

    except Exception as e:
      return (False,f'''🌐 Connection Error: {str(e)}''')

  def show_login_screen(self):
    '''Show premium login screen'''
    self.clear_screen()
    self.print_pyfiglet_box('LOGIN')
    print()
    self.print_section_header('SYSTEM INFORMATION')
    print()
    self.print_colored(f'''   🖥️  Device ID: {self.device_id}''','YELLOW')
    self.print_colored(f'''   📅 Date: {datetime.now().strftime('%Y-%m-%d')}''','BLUE')
    self.print_colored(f'''   ⏰ Time: {datetime.now().strftime('%H:%M:%S')}''','CYAN')
    print()
    self.print_section_header('SERVER CONNECTION')
    print()
    self.print_colored('   🌐 Checking server status...','CYAN')
    if not self.check_server():
      self.print_colored('   ❌ Server unavailable!','RED','BRIGHT')
      print()
      self.print_colored('   🔧 Troubleshooting:','YELLOW')
      self.print_colored('     • Check internet connection','YELLOW')
      self.print_colored('     • Verify server status','YELLOW')
      self.print_colored('     • Contact @XThrlen','YELLOW')
      print()
      input(Fore.YELLOW+'   Press Enter to retry... '+Style.RESET_ALL)
      return False
    else:
      self.print_colored('   ✅ Server connection established!','GREEN','BRIGHT')
      print()
      return True

  def get_premium_input(self,prompt):
    '''Get premium style input'''
    if COLORAMA_AVAILABLE:
      return input(Fore.CYAN+'   🔑 '+prompt+Fore.YELLOW+' ➤ '+Style.RESET_ALL)
    else:
      return input('   🔑 '+prompt+' ➤ ')

  def show_success_screen(self):
    '''Show premium success screen'''
    self.clear_screen()
    self.print_pyfiglet_box('SUCCESS')
    print()
    self.print_colored('               🎉 WELCOME TO PREMIUM ACCESS 🎉','GREEN','BRIGHT')
    print()
    self.print_colored('          ✨ All premium features are now unlocked! ✨','CYAN')
    print()
    self.print_colored('            🚀 Initializing your workspace...','YELLOW')
    time.sleep(1.0)

  def show_error_screen(self,message):
    '''Show premium error screen'''
    self.clear_screen()
    self.print_pyfiglet_box('ERROR')
    print()
    self.print_colored('                    '+message,'RED','BRIGHT')
    print()
    self.print_section_header('TROUBLESHOOTING')
    print()
    if 'Invalid License Key' in message:
      self.print_colored('   🔑 Get valid license from:','YELLOW')
      self.print_colored('      • Contact @XThrlen','YELLOW')
      self.print_colored('      • Verify license format','YELLOW')
      self.print_colored('      • Check for typos','YELLOW')
    else:
      if 'License Disabled' in message:
        self.print_colored('   📞 Contact support:','YELLOW')
        self.print_colored('      • Your license has been disabled','YELLOW')
        self.print_colored('      • Reactivation may be required','YELLOW')
        self.print_colored('      • Contact for assistance','YELLOW')
      else:
        self.print_colored('   🌐 Connection issues:','YELLOW')
        self.print_colored('      • Check internet Connection','YELLOW')
        self.print_colored('      • Server Might Be Down','YELLOW')
        self.print_colored('      • Maintenance  Mode Check Top Messger ','YELLOW')

    print()
    time.sleep(3)

  def login(self):
    while True:
        if not self.show_login_screen():
            continue

        print()
        self.print_section_header('ENTER LICENSE KEY')
        print()
        saved_key = load_saved_key()

        if saved_key:
            self.print_colored("   ⚡ Auto login initialising....", "BLUE", "BRIGHT")
            key = saved_key
            time.sleep(1)
        else:
            key = self.get_premium_input('License Key ').strip()

        if not key:
            self.print_colored('   ❌ License key cannot be empty!', 'RED', 'BRIGHT')
            time.sleep(2)
            continue

        save_key(key)

        success, message = self.validate_key(key)

        if not success:
            delete_key()

        if success:
            self.is_logged_in = True
            self.user_key = key
            self.show_success_screen()
            main()
            return True
        else:
            self.show_error_screen(message)
            print()
            retry = self.get_premium_input('Retry login? (y/n) ').lower()
            if retry != 'y':
                self.print_colored('\n   👋 Thank you for using our premium service!', 'BLUE')
                time.sleep(2)
                return False
            else:
                continue

  def get_login_status(self):
    return self.is_logged_in

  def logout(self):
    self.is_logged_in = False
    self.user_key = ''
    self.print_colored('\n   👋 Logged out successfully! Thank you for using our premium service.','BLUE','BRIGHT')
    time.sleep(2)

import itertools as it
import math
import struct
import zlib
import re
import traceback
from dataclasses import dataclass
from functools import lru_cache
from pathlib import PurePath, Path
from typing import List, Optional
import shutil
import sys
import uuid
import requests
import os
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt
from rich.align import Align
from rich.rule import Rule
from rich.text import Text
from rich.table import Table
from rich.layout import Layout
from rich import box
from rich.columns import Columns
from rich.progress import Progress, SpinnerColumn, TextColumn, BarColumn, TaskProgressColumn, TimeRemainingColumn, TimeElapsedColumn
from colorama import init, Fore, Style
import pyfiglet
import gmalg
from Crypto.Cipher import AES
from Crypto.Cipher.AES import MODE_CBC
from Crypto.Hash import SHA1
from Crypto.Util.Padding import unpad, pad
from zstandard import ZstdDecompressor, ZstdCompressor, ZstdCompressionDict, DICT_TYPE_AUTO
from pathlib import Path
import itertools
import zipfile
import json
init(autoreset=True)
console = Console()
if not hasattr(itertools,'batched'):
  def batched(iterable,n):
    it = iter(iterable)
    while (batch := tuple(itertools.islice(it,n))):
      yield batch

  itertools.batched = batched

# ========== CONSTANTS ==========
ZUC_KEY = bytes.fromhex('01010101010101010101010101010101')
ZUC_IV = bytes.fromhex('FFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFF')

RSA_MOD_1 = bytes.fromhex(
    'CBE8B9F2504050EF9831B719E9A6249A6D238505ADE909BDE78C180DED6072A0C3347B8AF4780E1F212D952D82D4BF7F233C1ECA499E1F9D9A85B4FAD759F54BABC1666C5DE411EA9E4B2374425DD6C6F54333BBC8F2610FE6063E4D0D6C21A671A8F7C3740555E5DC06D4E1691C456DB4116C0C012BF7B206E8311AAAEC689952BF804EF638F09D5822B4117B114208F14DEB459E80CB770E5B0D7978E21F5E6CED4999D3583108221A7AB28B960277ADB5690A332784019D9C195BE4EA9EA0A09459010F236465DE0D59C3EF7324E954E1118D93EE19F299760C2CDB963CE87973EA5ECC9BBE81C27D4C7C8572AC07E9BCEAC9BD72AB7A56A3C0AD736ABCE4')
RSA_MOD_2 = bytes.fromhex(
    '7F58E8A39A4DA4E87357DDD650EAA16D3B5CE95B213D1030A662566444796A78A84AE9AC3DBFFDE7F41094896696835DAF13B89E6EC2B84963B1B1BAF7151DA245C3FBFAE2A6AE18B2684D03F9229DE2C91440F2A3A3BCDE1E5680C16722A88039C73560D5D43F4B6562C2EEA5B1D926D86B51108A2643C70FB74D6442CE3A08339B8FD8F660AE88129B7AB8C46F2FA58124485CCCB1E987B05A6DA65A01858ED3F89905449AE42BB07290FCB9994BF22E26610BCABB9804783A3B9587917F3D97316EDDA15C5E13F79066407B55A93B291B68A4AC42A98D6E35FED84B14A792D154E62028DDAD20FC301951E5924BE9AD62FB719DD94CC30CAB871BEC4377A8')

SIMPLE1_DECRYPT_KEY = 0x79

SIMPLE2_DECRYPT_KEY = bytes.fromhex('E55B4ED1')
SIMPLE2_BLOCK_SIZE = 16

SM4_SECRET_4 = "eb691efea914241317a8"
SM4_SECRET_2 = "Q0hVTKey$as*1ZFlQCiA"

SM4_SECRET_NEW = [
    "xG2qW5lP7lV2iN5fN5pG",
    "xT1cJ6dL5wC0kK1rB4dK",
    "qC4jS5bZ6fL5xE6nD4zA",
    "gD4jQ2aL3bS3lC3xT0iW",
    "xU1yQ8wE9zY3gZ3bT5aE",
    "uQ3cO2dX7xY4xU7gH7iS",
    "gW1fR0jK6wQ4oN0oK1kZ",
    "aJ4pV7iZ7pU4wP2aC2cZ",
    "cX6jT3cM2oT3vK0kJ1qN",
    "iT2vS0cS6yT6cZ1sE1lO",
    "hM1pH9iY8wM9hT4lN5uJ",
    "kG6bC8jK0fL0dE4sH4mL",
    "dB6lB3vE0eZ8wM8rI0aC",
    "tP7sP7nI9rA2vQ4cV5yQ",
    "aT0cL1yN4pT3sZ7eM2vY",
    "uV6fU8fC9zN3mP5dH8mN",
    "rT6aQ6oZ1yM0gO5tO1aN"
]


EM_SIMPLE1 = 1
EM_SIMPLE2 = 16 
EM_SM4_2 = 2
EM_SM4_4 = 4
EM_SM4_NEW_BASE = 31
EM_SM4_NEW_MASK = ~EM_SM4_NEW_BASE
EM_UNKNOWN_17 = 17

CM_NONE = 0
CM_ZLIB = 1
CM_ZSTD = 6
CM_ZSTD_DICT = 8
CM_MASK = 15

# ========== SM4 IMPLEMENTATION ==========
class SM4:
    """SM4 Algorithm Implementation."""
    
    _S_BOX = bytes([
        0x34, 0x66, 0x25, 0x74, 0x89, 0x78, 0xE4, 0xA9, 0x5A, 0x41, 0xBC, 0x7A, 0xD6, 0x16, 0x21, 0x23,
        0x4D, 0x61, 0xDA, 0x94, 0x9B, 0xDF, 0x13, 0x3C, 0x69, 0x3A, 0x31, 0x0A, 0x5F, 0xD7, 0x99, 0x95,
        0xF1, 0xAE, 0x72, 0x3D, 0x07, 0x60, 0x24, 0xB6, 0x98, 0xEE, 0xC4, 0xA2, 0x2D, 0x88, 0xDD, 0x8D,
        0x04, 0xEA, 0xBB, 0x11, 0xCA, 0x3E, 0x5D, 0xA1, 0xF6, 0x3F, 0xB0, 0x97, 0x80, 0x47, 0x2B, 0xA6,
        0xE6, 0xF7, 0xD9, 0xB1, 0x59, 0xC0, 0x7C, 0xBE, 0x54, 0x28, 0xB7, 0x7E, 0x4F, 0xF8, 0x43, 0x6E,
        0xA0, 0x50, 0x0E, 0xF5, 0x90, 0xB8, 0xFB, 0xA3, 0x7B, 0x62, 0x19, 0x46, 0x03, 0x2A, 0xB9, 0x8F,
        0x9F, 0x77, 0xB4, 0x5B, 0x83, 0x87, 0x08, 0xEB, 0xE2, 0x1E, 0x42, 0xF0, 0x0F, 0xE8, 0x71, 0x6A,
        0x75, 0xAD, 0x55, 0x1F, 0xB5, 0xAB, 0x33, 0xFA, 0x7F, 0x15, 0xBD, 0x85, 0xD8, 0x06, 0x68, 0xB3,
        0x52, 0x30, 0x48, 0x0B, 0x00, 0xED, 0xEF, 0xB2, 0x57, 0x8E, 0xE7, 0x6C, 0xD5, 0xE5, 0x2E, 0x53,
        0x82, 0x05, 0xF9, 0x81, 0xF4, 0x56, 0xBF, 0x8C, 0x4B, 0xE3, 0xDB, 0x4A, 0x91, 0x4C, 0x2C, 0xD3,
        0x40, 0x29, 0x4E, 0x20, 0x14, 0x36, 0x79, 0x09, 0x6F, 0xD1, 0x37, 0xE0, 0x39, 0x0C, 0x8A, 0x92,
        0x38, 0x12, 0x35, 0x6D, 0xE1, 0xFD, 0x93, 0x9A, 0x17, 0xD4, 0xC9, 0x9C, 0x6B, 0x84, 0x26, 0x9D,
        0xAF, 0x76, 0xC1, 0x9E, 0xD0, 0x96, 0xC5, 0xCB, 0xE9, 0x73, 0x49, 0xD2, 0xCD, 0x64, 0xC3, 0xC7,
        0x01, 0x7D, 0xF3, 0xAC, 0xFC, 0xDE, 0xA4, 0x44, 0x32, 0x1B, 0xC2, 0xBA, 0x1C, 0x02, 0xC6, 0x27,
        0x45, 0x8B, 0xF2, 0x18, 0xA7, 0x10, 0x51, 0x1D, 0xC8, 0xCF, 0x63, 0xFF, 0x2F, 0x0D, 0x58, 0xCE,
        0x65, 0xA5, 0xDC, 0x1A, 0x3B, 0x86, 0xFE, 0x22, 0x5C, 0xA8, 0x5E, 0x67, 0xAA, 0xEC, 0x70, 0xCC
    ])

    _FK = [
        0x46970E9C, 0x4BC0685E, 0x59056186, 0xBCA2491E
    ]

    _CK = [
        0x000EB92B, 0x3A0AE783, 0x9E3B5C67, 0xADDBDABF, 0x7B7484CB, 0x49156C63, 0xC79AB5E7, 0x79EC9CFF,
        0x1725BEAB, 0x2FB89CA3, 0x24808AD7, 0xDDD28B1F, 0x4740DA4B, 0xBBC3EA73, 0x247B30E7, 0x91BE385F,
        0x0401248B, 0x45FCD3A3, 0x530B4CE7, 0xC68DD35F, 0xE3D16C2B, 0x4F698C13, 0x6B92C747, 0x769EFB1F,
        0x4C73BE9B, 0xC942B193, 0xAD80D827, 0x372FB33F, 0x13CB6AAB, 0x2BDC0AA3, 0x17A4A247, 0xD5E96CAF
    ]

    @staticmethod
    def ROL32(x, n):
        return ((x << n) & 0xFFFFFFFF) | (x >> (32 - n))

    @staticmethod
    def _BS(X):
        return ((SM4._S_BOX[(X >> 24) & 0xff] << 24) |
                (SM4._S_BOX[(X >> 16) & 0xff] << 16) |
                (SM4._S_BOX[(X >> 8) & 0xff] << 8) |
                (SM4._S_BOX[X & 0xff]))

    @staticmethod
    def _T0(X):
        X = SM4._BS(X)
        return X ^ SM4.ROL32(X, 2) ^ SM4.ROL32(X, 10) ^ SM4.ROL32(X, 18) ^ SM4.ROL32(X, 24)

    @staticmethod
    def _T1(X):
        X = SM4._BS(X)
        return X ^ SM4.ROL32(X, 13) ^ SM4.ROL32(X, 23)

    @staticmethod
    def _key_expand(key: bytes, rkey: list):
        K0 = int.from_bytes(key[0:4], "big") ^ SM4._FK[0]
        K1 = int.from_bytes(key[4:8], "big") ^ SM4._FK[1]
        K2 = int.from_bytes(key[8:12], "big") ^ SM4._FK[2]
        K3 = int.from_bytes(key[12:16], "big") ^ SM4._FK[3]

        for i in range(0, 32, 4):
            K0 = K0 ^ SM4._T1(K1 ^ K2 ^ K3 ^ SM4._CK[i])
            rkey[i] = K0
            K1 = K1 ^ SM4._T1(K2 ^ K3 ^ K0 ^ SM4._CK[i + 1])
            rkey[i + 1] = K1
            K2 = K2 ^ SM4._T1(K3 ^ K0 ^ K1 ^ SM4._CK[i + 2])
            rkey[i + 2] = K2
            K3 = K3 ^ SM4._T1(K0 ^ K1 ^ K2 ^ SM4._CK[i + 3])
            rkey[i + 3] = K3

    @classmethod
    def key_length(cls):
        return 16

    @classmethod
    def block_length(cls):
        return 16

    def __init__(self, key: bytes):
        if len(key) != self.key_length():
            raise ValueError(f"Key must be {self.key_length()} bytes")

        self._key = key
        self._rkey = [0] * 32
        SM4._key_expand(self._key, self._rkey)
        self._block_buffer = bytearray()

    def encrypt(self, block: bytes) -> bytes:
        if len(block) != self.block_length():
            raise ValueError(f"Block must be {self.block_length()} bytes")

        RK = self._rkey
        X0 = int.from_bytes(block[0:4], "big")
        X1 = int.from_bytes(block[4:8], "big")
        X2 = int.from_bytes(block[8:12], "big")
        X3 = int.from_bytes(block[12:16], "big")

        for i in range(0, 32, 4):
            X0 = X0 ^ SM4._T0(X1 ^ X2 ^ X3 ^ RK[i])
            X1 = X1 ^ SM4._T0(X2 ^ X3 ^ X0 ^ RK[i + 1])
            X2 = X2 ^ SM4._T0(X3 ^ X0 ^ X1 ^ RK[i + 2])
            X3 = X3 ^ SM4._T0(X0 ^ X1 ^ X2 ^ RK[i + 3])

        BUFFER = self._block_buffer
        BUFFER.clear()
        BUFFER.extend(X3.to_bytes(4, "big"))
        BUFFER.extend(X2.to_bytes(4, "big"))
        BUFFER.extend(X1.to_bytes(4, "big"))
        BUFFER.extend(X0.to_bytes(4, "big"))
        return bytes(BUFFER)

    def decrypt(self, block: bytes) -> bytes:
        if len(block) != self.block_length():
            raise ValueError(f"Block must be {self.block_length()} bytes")

        RK = self._rkey
        X0 = int.from_bytes(block[0:4], "big")
        X1 = int.from_bytes(block[4:8], "big")
        X2 = int.from_bytes(block[8:12], "big")
        X3 = int.from_bytes(block[12:16], "big")

        for i in range(0, 32, 4):
            X0 = X0 ^ SM4._T0(X1 ^ X2 ^ X3 ^ RK[31 - i])
            X1 = X1 ^ SM4._T0(X2 ^ X3 ^ X0 ^ RK[30 - i])
            X2 = X2 ^ SM4._T0(X3 ^ X0 ^ X1 ^ RK[29 - i])
            X3 = X3 ^ SM4._T0(X0 ^ X1 ^ X2 ^ RK[28 - i])

        BUFFER = self._block_buffer
        BUFFER.clear()
        BUFFER.extend(X3.to_bytes(4, "big"))
        BUFFER.extend(X2.to_bytes(4, "big"))
        BUFFER.extend(X1.to_bytes(4, "big"))
        BUFFER.extend(X0.to_bytes(4, "big"))
        return bytes(BUFFER)
        
TOOL_NAME = 'SRCHUB'
BASE_DIR = Path.cwd()/TOOL_NAME
FOLDER_STRUCTURE = {'ZSDIC':['INPUT','REPACKED','EDITED','UNPACKED','SEARCH_RESULTS','COMPARE_DAT'],'MINI_OBB':['INPUT','REPACKED','EDITED','UNPACKED','SEARCH_RESULTS','COMPARE_DAT'],'OD_PAK':['INPUT','REPACKED','EDITED','UNPACKED','SEARCH_RESULTS','COMPARE_DAT'],'GAMEPATCH':['INPUT','REPACKED','EDITED','UNPACKED','SEARCH_RESULTS','COMPARE_DAT'],'ANTIRESET':['ORG_OBB','MODDED_OBB']}        
#=================== REPACK MENU FUNCTION ==================              
def normal_then_chunk_repack(folder_type: str, type_name: str):
    '''
    SAFE PIPELINE (NO handle_repack MODIFICATION REQUIRED)

    1) Normal Repack (existing function)
    2) Pick output pak from REPACKED
    3) Chunk Repack on that pak
    4) Delete temp normal pak
    '''
    console.print('[cyan]💛 Non Chunk + Chunk Repack [/cyan]')
    console.print('[yellow]🔁 Step 1: Non Chunk Repack[/yellow]')
    handle_repack(folder_type, type_name)

    repacked_dir = BASE_DIR / folder_type / 'REPACKED'
    if not repacked_dir.exists():
        console.print('[red]❌ REPACKED folder not found[/red]')
        time.sleep(1.9)
        return None

    repacked_paks = sorted(repacked_dir.glob('*.pak'), key=lambda p: p.stat().st_mtime, reverse=True)
    if not repacked_paks:
        console.print('[red]❌ No repacked PAK found[/red]')
        time.sleep(1.9)
        return None

    normal_pak = repacked_paks[0]
    console.print(f'''[green]✔ Non Chunk Repack Output:[/] {normal_pak.name}''')

    console.print('[yellow]🧩 Step 2: Chunk Repack[/yellow]')
    edited_dir = BASE_DIR / folder_type / 'EDITED'
    if not edited_dir.exists() or not any(edited_dir.rglob('*')):
        console.print('[red]❌ EDITED folder empty[/red]')
        time.sleep(1.5)
        return None

    final_pak = repacked_dir / normal_pak.name
    is_od_pack = folder_type == 'OD_PAK'
    pak_instance = TencentPakFile(normal_pak, is_od=is_od_pack)
    chunk_repack_extracted(pak_instance, edited_dir, final_pak)

    console.print(Panel(f'''[bold green]✅ Non Chunk + Chunk Repack Completed[/bold green]\n[cyan]{final_pak.name}[/cyan]''', border_style='green'))
    Prompt.ask('[white]Press Enter to continue...[/white]', default='')
    return None
#============== TARGATED EXTRACT ================
from concurrent.futures import ThreadPoolExecutor, as_completed
from rich.progress import Progress, SpinnerColumn, BarColumn, TextColumn
import threading, os, time, mmap


def unpack_file_blocks_using_filename(folder_type: str):
    console.print(f"[cyan]📦 Unpack File Using File Name[/cyan]\n[white]Module:[/] {folder_type}")

    pak_file = select_pak_file(folder_type, 'Select PAK File')
    if not pak_file:
        time.sleep(1.9)
        return None

    pak_file = Path(pak_file)
    pak_instance = TencentPakFile(pak_file)

    target_filename = Prompt.ask(
        'Enter exact file name (with extension)',
        console=console
    ).strip()

    if not target_filename:
        console.print('[red]❌ No filename entered[/red]')
        time.sleep(1.9)
        return None

    # ===== Mode =====
    console.print('\n[cyan]Extraction Mode[/cyan]')
    console.print('  1️⃣ Non Chunk Extract')
    console.print('  2️⃣ Chunk Extract')

    mode = Prompt.ask('Choose mode', choices=['1', '2'], default='2', console=console)

    output_root = BASE_DIR / folder_type / 'SINGLE_UNPACK'

    found = False

    for dir_path, files in pak_instance._index.items():
        entry = files.get(target_filename)
        if not entry:
            continue

        found = True

        file_base = Path(target_filename).stem
        file_ext = Path(target_filename).suffix

        indices = PakCrypto.generate_block_indices(
            len(entry.compressed_blocks),
            entry.encryption_method
        )

        # ===== OPEN MMAP =====
        with open(pak_file, 'rb') as f:
            mm = mmap.mmap(f.fileno(), 0, access=mmap.ACCESS_READ)

            # ===== Worker =====
            def process_block(idx):
                try:
                    block = entry.compressed_blocks[idx]

                    raw_size = block.end - block.start

                    # 🔐 alignment
                    if entry.encrypted:
                        read_size = PakCrypto.align_encrypted_content_size(
                            raw_size, entry.encryption_method
                        )
                    else:
                        read_size = raw_size

                    data = mm[block.start:block.start + read_size]

                    if entry.encrypted:
                        data = PakCrypto.decrypt_block(
                            data, Path(target_filename), entry.encryption_method
                        )

                    if entry.compression_method != CM_NONE:
                        try:
                            data = PakCompression.decompress_block(
                                data,
                                pak_instance._zstd_dict,
                                entry.compression_method
                            )
                        except:
                            return idx, b''

                    return idx, data

                except:
                    return idx, b''

            # =========================
            # MODE 1 (FULL FILE)
            # =========================
            if mode == '1':
                out_path = output_root / file_base / dir_path / target_filename
                out_path.parent.mkdir(parents=True, exist_ok=True)

                full_data = bytearray()

                for idx in indices:
                    _, data = process_block(idx)
                    full_data.extend(data)

                out_path.write_bytes(full_data)
                console.print(f"[bold green]✅ File Extracted:[/] {out_path}")
                mm.close()
                break

            # =========================
            # MODE 2 (GOD THREADING)
            # =========================
            out_dir = output_root / file_base
            out_dir.mkdir(parents=True, exist_ok=True)

            cpu = os.cpu_count() or 4

            # 🧠 smart scaling
            if len(indices) < 5:
                max_workers = 2
            elif len(indices) < 20:
                max_workers = min(4, cpu)
            else:
                max_workers = min(8, cpu * 2)

            total_bytes = 0
            start_time = time.time()

            with Progress(
                SpinnerColumn(),
                TextColumn("[progress.description]{task.description}"),
                BarColumn(),
                TextColumn("{task.percentage:>3.0f}%"),
                console=console
            ) as progress:

                task = progress.add_task("⠋ Extracting...", total=len(indices))

                # ⚡ batch submit (reduces overhead)
                batch_size = 16
                batches = [
                    indices[i:i + batch_size]
                    for i in range(0, len(indices), batch_size)
                ]

                with ThreadPoolExecutor(max_workers=max_workers) as executor:
                    for batch in batches:
                        futures = [executor.submit(process_block, idx) for idx in batch]

                        for future in as_completed(futures):
                            idx, data = future.result()

                            total_bytes += len(data)

                            out_file = out_dir / f"{file_base}_{idx}{file_ext}"
                            out_file.write_bytes(data)

                            # 📊 speed
                            elapsed = time.time() - start_time
                            speed = (total_bytes / 1024 / 1024) / elapsed if elapsed > 0 else 0

                            progress.update(
                                task,
                                advance=1,
                                description=f"⠋ Extracting... {speed:.2f} MB/s"
                            )

            mm.close()

        console.print(
            f"[bold green]✅ Total Blocks Extracted:[/] {len(indices)}\n"
            f"[cyan]📁 Output:[/] {out_dir}"
        )
        break

    if not found:
        console.print(f"[red]❌ File not found in PAK:[/] {target_filename}")

    Prompt.ask('[yellow]Press Enter to continue...[/yellow]', console=console, default='')
    return None
#=========== 2. CHUNCK REPACK ==============
CHUNK_64KB = 65536

def auto_split_big_chunks_for_repack(edited_dir: Path) -> int:
  chunk_pattern = re.compile('^(?P<base>.+)_(?P<idx>\\d+)(?P<ext>\\.[^.]+)$')

  all_files = [f for f in edited_dir.rglob('*') if f.is_file()]
  if not all_files:
    console.print('[yellow]⚠ EDITED folder empty hai[/yellow]')
    time.sleep(1.9)
    return 0

  valid_chunks = []
  big_files = []
  small_rename = []

  for f in all_files:
    m = chunk_pattern.match(f.name)
    size = f.stat().st_size

    if m:
      if size <= CHUNK_64KB:
        valid_chunks.append(f)
        continue
      big_files.append(f)
      continue

    if size > CHUNK_64KB:
      big_files.append(f)
      continue

    small_rename.append(f)

  # UI unchanged
  table = Table(box=box.SIMPLE, show_header=True)
  table.add_column('Category', style='bold')
  table.add_column('Count', justify='center')
  table.add_column('Action', style='dim')
  table.add_row('[green]✔ Valid Chunks (≤64KB)[/green]', str(len(valid_chunks)), 'No change')
  table.add_row('[cyan]📝 Small Files (≤64KB, no _N)[/cyan]', str(len(small_rename)), 'Rename → filename_0.ext')
  table.add_row('[yellow]⚡ Big Files (>64KB)[/yellow]', str(len(big_files)), 'Auto Split → 64KB chunks')
  console.print(table)

  renamed_count = 0
  split_count = 0

  # ✅ RENAME
  if small_rename:
    console.print(f'\n[cyan]📝 {len(small_rename)} file(s) For Chunk Repack...[/cyan]\n')

    for small_file in small_rename:
      stem = small_file.stem
      ext = small_file.suffix
      new_name = f'{stem}_0{ext}'
      new_path = small_file.parent / new_name

      if new_path.exists():
        console.print(f'  [yellow]↷ Skip (already exists):[/] {new_name}')
        continue

      if not small_file.exists():
        console.print(f'  [red]✗ Missing:[/] {small_file}')
        continue

      try:
        small_file.rename(new_path)
        size_kb = new_path.stat().st_size // 1024
        console.print(f'  [cyan]✔ Renamed:[/] [white]{small_file.name}[/] [dim]→[/] [green]{new_name}[/] [dim]({size_kb}KB)[/]')
        renamed_count += 1
      except Exception as e:
        console.print(f'  [red]✗ Rename failed for {small_file.name}: {e}[/red]')

  # ✅ SPLIT (always if exists)
  if big_files:
    console.print(f'\n[yellow]⚡ {len(big_files)} big file(s) ko split kar raha hoon...[/yellow]\n')

    with Progress(SpinnerColumn(), TextColumn('[progress.description]{task.description}'),
                  BarColumn(), TaskProgressColumn(), TimeElapsedColumn(),
                  console=console, expand=True) as progress:

      task = progress.add_task('[yellow]Splitting...', total=len(big_files))

      for big_file in big_files:
        stem = big_file.stem
        ext = big_file.suffix
        m = chunk_pattern.match(big_file.name)
        base_stem = m.group('base') if m else stem

        try:
          data = big_file.read_bytes()
          total_size = len(data)
          num_chunks = math.ceil(total_size / CHUNK_64KB)

          for i in range(num_chunks):
            chunk_data = data[i*CHUNK_64KB:(i+1)*CHUNK_64KB]
            out_path = big_file.parent / f'{base_stem}_{i}{ext}'
            out_path.write_bytes(chunk_data)

          big_file.unlink()

          progress.print(f'  [green]✔ Split:[/] [white]{big_file.name}[/] [dim]({total_size//1024}KB → {num_chunks} chunks × 64KB)[/]')
          split_count += 1

        except Exception as e:
          progress.print(f'  [red]✗ Split failed for {big_file.name}: {e}[/red]')

        progress.advance(task)

  # ✅ FINAL REPORT (accurate)
  lines = ['[bold green]✅ Auto Chunk Prep Complete[/bold green]']

  if small_rename:
    lines.append(f'[cyan]Renamed to _0 format:[/] [white]{renamed_count}[/]')

  if big_files:
    lines.append(f'[yellow]Split into 64KB chunks:[/] [white]{split_count}[/]')

  lines.append('[dim]All Set![/dim]')

  console.print(Panel('\n'.join(lines),
                      title='🔪 Chunk Prep Report',
                      border_style='green',
                      padding=(0, 2)))

  return renamed_count + split_count
    
def chunk_repack_extracted(pak_instance, edited_dir: Path, target_pak_path: Path):
  console.print('[cyan]🧩 Chunk Repack (Per-Chunk Mode)[/cyan]')

  chunk_pattern = re.compile('^(?P<base>.+)_(?P<idx>\\d+)(?P<ext>\\.[^.]+)$')
  chunk_files = []

  for f in edited_dir.rglob('*'):
    if not f.is_file():
      continue

    m = chunk_pattern.match(f.name)
    if not m:
      continue

    base_filename = m.group('base') + m.group('ext')
    chunk_index = int(m.group('idx'))
    chunk_files.append((f, base_filename, chunk_index))

  if not chunk_files:
    console.print('[yellow]⚠ No chunk files found in EDITED folder[/yellow]')
    time.sleep(1.9)
    return None

  with open(target_pak_path, 'r+b') as f_pak:
    for src_file, base_filename, chunk_index in chunk_files:
      found = False

      for dir_path, files in pak_instance._index.items():
        entry = files.get(base_filename)

        if entry:
          found = True
          console.print(f'''[yellow]-> CHUNK REPACK:[/] {base_filename} | Block #{chunk_index}''')

          indices = PakCrypto.generate_block_indices(
              len(entry.compressed_blocks),
              entry.encryption_method
          )

          if chunk_index >= len(indices):
            console.print(f'''[red]❌ Invalid chunk index {chunk_index} (max {len(indices)-1})[/red]''')
            break

          real_idx = indices[chunk_index]
          block_meta = entry.compressed_blocks[real_idx]
          max_space = block_meta.end - block_meta.start

          plain_chunk = src_file.read_bytes()

          # ✅ FIXED compression logic
          if entry.compression_method != CM_NONE:
            comp_data = PakCompression.compress_block(
                plain_chunk,
                pak_instance._zstd_dict,
                entry.compression_method
            )
          else:
            comp_data = plain_chunk

          if entry.encrypted:
            comp_data = PakCrypto.encrypt_block(
                comp_data,
                Path(base_filename),
                entry.encryption_method
            )

          aligned_len = PakCrypto.align_encrypted_content_size(
              len(comp_data),
              entry.encryption_method
          )

          if aligned_len > max_space and entry.compression_method == CM_ZLIB:
            for level in (9, 6, 3, 1):
              tmp = zlib.compress(plain_chunk, level)

              if entry.encrypted:
                tmp = PakCrypto.encrypt_block(
                    tmp,
                    Path(base_filename),
                    entry.encryption_method
                )

              tmp_aligned = PakCrypto.align_encrypted_content_size(
                  len(tmp),
                  entry.encryption_method
              )

              if tmp_aligned <= max_space:
                comp_data = tmp
                aligned_len = tmp_aligned
                break

          if aligned_len > max_space:
            console.print(f'''[yellow]⚠ Block too large ({aligned_len} > {max_space}), skipping[/yellow]''')
            break

          f_pak.seek(block_meta.start)
          f_pak.write(comp_data)

          if aligned_len > len(comp_data):
            f_pak.write(b'\x00' * (aligned_len - len(comp_data)))

          console.print(f'''[green]✔ Repacked {base_filename} block #{chunk_index}[/green]''')
          break

      if not found:
        console.print(f'''[red]❌ Original file not found for {src_file.name}[/red]''')

  return None
# ========== UTILITY CLASSES ==========
class Misc:
    @staticmethod
    def pad_to_n(data: bytes, n: int) -> bytes:
        assert n > 0
        padding = n - (len(data) % n)
        if padding == n:
            return data
        return data + b'\x00' * padding

    @staticmethod
    def align_up(x: int, n: int) -> int:
        return ((x + n - 1) // n) * n


class Reader:
    def __init__(self, buffer, cursor=0):
        self._buffer = buffer
        self._cursor = cursor

    def u1(self, move_cursor=True) -> int:
        return self.unpack('B', move_cursor=move_cursor)[0]

    def u4(self, move_cursor=True) -> int:
        return self.unpack('<I', move_cursor=move_cursor)[0]

    def u8(self, move_cursor=True) -> int:
        return self.unpack('<Q', move_cursor=move_cursor)[0]

    def i1(self, move_cursor=True) -> int:
        return self.unpack('b', move_cursor=move_cursor)[0]

    def i4(self, move_cursor=True) -> int:
        return self.unpack('<i', move_cursor=move_cursor)[0]

    def i8(self, move_cursor=True) -> int:
        return self.unpack('<q', move_cursor=move_cursor)[0]

    def s(self, n: int, move_cursor=True) -> bytes:
        return self.unpack(f'{n}s', move_cursor=move_cursor)[0]

    def unpack(self, f: str | bytes, offset=0, move_cursor=True):
        x = struct.unpack_from(f, self._buffer, self._cursor + offset)
        if move_cursor:
            self._cursor += struct.calcsize(f)
        return x

    def string(self, move_cursor=True) -> str:
        length = self.i4(move_cursor=move_cursor)
        if length == 0:
            return str()
        assert length > 0
        offset = 0 if move_cursor else 4
        return self.unpack(f'{length}s', offset=offset, move_cursor=move_cursor)[0].rstrip(b'\x00').decode()


class PakInfo:
    def __init__(self, buffer, keystream: list[int]):
        def decrypt_index_encrypted(x: int) -> int:
            MASK_8 = 0xFF
            return (x ^ keystream[3]) & MASK_8

        def decrypt_magic(x: int) -> int:
            return x ^ keystream[2]

        def decrypt_index_hash(x: bytes) -> bytes:
            key = struct.pack('<5I', *keystream[4:][:5])
            assert len(x) == len(key)
            return bytes(a ^ b for a, b in zip(x, key))

        def decrypt_index_size(x: int) -> int:
            return x ^ ((keystream[10] << 32) | keystream[11])

        def decrypt_index_offset(x: int) -> int:
            return x ^ ((keystream[0] << 32) | keystream[1])

        reader = Reader(buffer[-PakInfo._mem_size(-1):])

        self.index_encrypted: bool = decrypt_index_encrypted(reader.u1()) == 1
        self.magic: int = decrypt_magic(reader.u4())
        self.version: int = reader.u4()
        self.index_hash: bytes = decrypt_index_hash(reader.s(20)) if self.version >= 6 else bytes()
        self.index_size: int = decrypt_index_size(reader.u8())
        self.index_offset: int = decrypt_index_offset(reader.u8())
        if self.version <= 3:
            self.index_encrypted = False

    @staticmethod
    def _mem_size(_: int) -> int:
        return 1 + 4 + 4 + 20 + 8 + 8


class TencentPakInfo(PakInfo):
    def __init__(self, buffer, keystream: list[int]):
        def decrypt_unk(x: bytes) -> bytes:
            key = struct.pack('<8I', *keystream[7:][:8])
            assert len(x) == len(key)
            return bytes(a ^ b for a, b in zip(x, key))

        def decrypt_stem_hash(x: int) -> int:
            return x ^ keystream[8]

        def decrypt_unk_hash(x: int) -> int:
            return x ^ keystream[9]

        super().__init__(buffer, keystream)

        reader = Reader(buffer[-TencentPakInfo._mem_size(self.version):])

        self.unk1: bytes = decrypt_unk(reader.s(32)) if self.version >= 7 else bytes()
        self.packed_key: bytes = reader.s(256) if self.version >= 8 else bytes()
        self.packed_iv: bytes = reader.s(256) if self.version >= 8 else bytes()
        self.packed_index_hash: bytes = reader.s(256) if self.version >= 8 else bytes()
        self.stem_hash: int = decrypt_stem_hash(reader.u4()) if self.version >= 9 else 0
        self.unk2: int = decrypt_unk_hash(reader.u4()) if self.version >= 9 else 0
        self.content_org_hash: bytes = reader.s(20) if self.version >= 12 else bytes()

    @staticmethod
    def _mem_size(version: int) -> int:
        size_for_7 = 32 if version >= 7 else 0
        size_for_8 = 256 * 3 if version >= 8 else 0
        size_for_9 = 4 * 2 if version >= 9 else 0
        size_for_12 = 20 if version >= 12 else 0
        return PakInfo._mem_size(version) + size_for_7 + size_for_8 + size_for_9 + size_for_12


class PakCompressedBlock:
    def __init__(self, reader: Reader):
        self.start: int = reader.u8()
        self.end: int = reader.u8()


class TencentPakEntry:
    def __init__(self, reader: Reader, version: int):
        self.content_hash: bytes = reader.s(20)
        if version <= 1:
            _ = reader.u8()
        self.offset: int = reader.u8()
        self.uncompressed_size: int = reader.u8()
        self.compression_method: int = reader.u4() & CM_MASK
        self.size: int = reader.u8()
        self.unk1: int = reader.u1() if version >= 5 else 0
        self.unk2: bytes = reader.s(20) if version >= 5 else bytes()
        
        # 🔥 FIX: Handle compressed blocks safely
        try:
            num_blocks = reader.u4() if self.compression_method != 0 and version >= 3 else 0
            if num_blocks > 0:
                self.compressed_blocks: list[PakCompressedBlock] = [PakCompressedBlock(reader) for _ in range(num_blocks)]
            else:
                self.compressed_blocks: list[PakCompressedBlock] = []
        except Exception as e:
            console.print(f"{YELLOW}⚠ Error reading compressed blocks: {e}{RESET}")
            self.compressed_blocks: list[PakCompressedBlock] = []
        
        self.compression_block_size: int = reader.u4() if version >= 4 else 0
        self.encrypted: bool = reader.u1() == 1 if version >= 4 else False
        self.encryption_method: int = reader.u4() if version >= 12 else 0
        self.index_new_sep: int = reader.u4() if version >= 12 else 0

    def _mem_size(self, version: int) -> int:
        size_for_123 = 20 + 8 + 8 + 4 + 8 + (8 if version == 1 else 0)
        size_for_4 = 4 + 1 if version >= 4 else 0
        size_for_compressed_blocks = 4 + len(self.compressed_blocks) * 16 if self.compressed_blocks else 0
        size_for_5 = 1 + 20 if version >= 5 else 0
        size_for_12 = 4 if version >= 12 else 0
        return size_for_123 + size_for_4 + size_for_5 + size_for_12 + size_for_compressed_blocks


class PakCrypto:
    class _LCG:
        def __init__(self, seed: int):
            self.state = seed

        def next(self) -> int:
            MASK_32 = 0xFFFFFFFF
            MSB_1 = 1 << 31

            def wrap(x: int) -> int:
                x &= MASK_32
                if not x & MSB_1:
                    return x
                else:
                    return ((x + MSB_1) & MASK_32) - MSB_1

            x1 = wrap(0x41C64E6D * self.state)
            self.state = wrap(x1 + 12345)
            x2 = wrap(x1 + 0x13038) if self.state < 0 else self.state
            return ((x2 >> 16) & MASK_32) % 0x7FFF

    @staticmethod
    def zuc_keystream() -> list[int]:
        if not gmalg:
            return [0] * 16
        try:
            zuc = gmalg.ZUC(ZUC_KEY, ZUC_IV)
            return [struct.unpack('>I', zuc.generate())[0] for _ in range(16)]
        except:
            return [0] * 16

    @staticmethod
    def _xorxor(buffer, x) -> bytes:
        return bytes(buffer[i] ^ x[i % len(x)] for i in range(len(buffer)))

    @staticmethod
    def _hashhash(buffer, n: int) -> bytes:
        if not SHA1:
            return b'\x00' * n
        result = bytes()
        for i in range(math.ceil(n / SHA1.digest_size)):
            result += SHA1.new(buffer).digest()
        if len(result) >= n:
            result = result[:n]
        else:
            result += b'\x00' * (n - len(result))
        return result

    @staticmethod
    def _meowmeow(buffer) -> bytes:
        def unpad(x):
            skip = 1 + next((i for i in range(len(x)) if x[i] != 0))
            return x[skip:]

        if len(buffer) < 43 or not SHA1:
            return bytes()

        x1 = buffer[1:][:SHA1.digest_size]
        x2 = buffer[SHA1.digest_size + 1:]
        x1 = PakCrypto._xorxor(x1, PakCrypto._hashhash(x2, len(x1)))
        x2 = PakCrypto._xorxor(x2, PakCrypto._hashhash(x1, len(x2)))

        part1, m = (x2[:SHA1.digest_size], x2[SHA1.digest_size:])
        if part1 != SHA1.new(b'\x00' * SHA1.digest_size).digest():
            return bytes()

        return unpad(m)

    @staticmethod
    def rsa_extract(signature: bytes, modulus: bytes) -> bytes:
        try:
            c = int.from_bytes(signature, 'little')
            n = int.from_bytes(modulus, 'little')
            e = 0x10001
            m = pow(c, e, n).to_bytes(256, 'little').rstrip(b'\x00')
            return PakCrypto._meowmeow(Misc.pad_to_n(m, 4))
        except:
            return b'\x00' * 32

    @staticmethod
    def _encrypt_simple1(plaintext) -> bytes:
        return bytes(x ^ SIMPLE1_DECRYPT_KEY for x in plaintext)

    @staticmethod
    def _decrypt_simple1(ciphertext) -> bytes:
        return bytes(x ^ SIMPLE1_DECRYPT_KEY for x in ciphertext)
    
    @staticmethod
    def _encrypt_simple2(plaintext) -> bytes:
        class RollingKey:
            def __init__(self, initial_value: int):
                self._value = initial_value

            def update(self, x: int) -> int:
                original_value = self._value
                self._value = x
                return original_value ^ x
        
        assert len(plaintext) % SIMPLE2_BLOCK_SIZE == 0
        
        initial_key, = struct.unpack('<I', SIMPLE2_DECRYPT_KEY)
        rolling_key = RollingKey(initial_key)
        ciphertext = (
            struct.pack('<I', rolling_key.update(x)) for x in struct.unpack(f'<{len(plaintext) // 4}I', plaintext)
        )
        return bytes(it.chain.from_iterable(ciphertext))

    @staticmethod
    def _decrypt_simple2(ciphertext) -> bytes:
        class RollingKey:
            def __init__(self, initial_value: int):
                self._value = initial_value

            def update(self, x: int) -> int:
                self._value ^= x
                return self._value

        assert len(ciphertext) % SIMPLE2_BLOCK_SIZE == 0

        initial_key, = struct.unpack('<I', SIMPLE2_DECRYPT_KEY)
        rolling_key = RollingKey(initial_key)
        plaintext = (
            struct.pack('<I', rolling_key.update(x)) for x in struct.unpack(f'<{len(ciphertext) // 4}I', ciphertext)
        )
        return bytes(it.chain.from_iterable(plaintext))

    @staticmethod
    @lru_cache(maxsize=1)
    def _derive_sm4_key(file_path: PurePath, encryption_method: int) -> bytes:
        if not SM4:
            return b'\x00' * 16
        part1 = file_path.stem.lower()
        if encryption_method == EM_SM4_2:
            secret = SM4_SECRET_2
        elif encryption_method == EM_SM4_4:
            secret = SM4_SECRET_4
        else:
            index = (encryption_method - EM_SM4_NEW_BASE) % len(SM4_SECRET_NEW)
            secret = f'{SM4_SECRET_NEW[index]}{encryption_method}'
        return SHA1.new(str(part1 + secret).encode()).digest()[:SM4.key_length()]

    @staticmethod
    @lru_cache(maxsize=1)
    def _sm4_context_for_key(key: bytes) -> SM4:
        return SM4(key) if SM4 else None

    @staticmethod
    def _encrypt_sm4(plaintext, file_path: PurePath, encryption_method: int) -> bytes:
        if not SM4:
            return plaintext
        padded_plaintext = pad(plaintext, SM4.block_length())
        key = PakCrypto._derive_sm4_key(file_path, encryption_method)
        sm4 = PakCrypto._sm4_context_for_key(key)
        return bytes(
            it.chain.from_iterable(
                sm4.encrypt(x) for x in it.batched(padded_plaintext, SM4.block_length())
            )
        )

    @staticmethod
    def _decrypt_sm4(ciphertext, file_path: PurePath, encryption_method: int) -> bytes:
        if not SM4:
            return ciphertext
        assert len(ciphertext) % SM4.block_length() == 0
        key = PakCrypto._derive_sm4_key(file_path, encryption_method)
        sm4 = PakCrypto._sm4_context_for_key(key)
        return bytes(
            it.chain.from_iterable(
                sm4.decrypt(x) for x in it.batched(ciphertext, SM4.block_length())
            )
        )

    @staticmethod
    def decrypt_index(ciphertext, pak_info: TencentPakInfo) -> bytes:
        if pak_info.version > 7 and AES:
            try:
                key = PakCrypto.rsa_extract(pak_info.packed_key, RSA_MOD_1)
                iv = PakCrypto.rsa_extract(pak_info.packed_iv, RSA_MOD_1)
                assert len(key) == 32 and len(iv) == 32
                aes = AES.new(key, MODE_CBC, iv[:16])
                return unpad(aes.decrypt(ciphertext), AES.block_size)
            except:
                return bytes(PakCrypto._decrypt_simple1(ciphertext))
        else:
            return bytes(PakCrypto._decrypt_simple1(ciphertext))

    @staticmethod
    def _is_simple1_method(encryption_method: int) -> bool:
        return encryption_method == EM_SIMPLE1

    @staticmethod
    def _is_simple2_method(encryption_method: int) -> bool:
        return encryption_method == EM_SIMPLE2

    @staticmethod
    def _is_sm4_method(encryption_method: int) -> bool:
        return (encryption_method == EM_SM4_2
                or encryption_method == EM_SM4_4
                or encryption_method & EM_SM4_NEW_MASK != 0)

    @staticmethod
    def align_encrypted_content_size(n: int, encryption_method: int) -> int:
        if PakCrypto._is_simple2_method(encryption_method):
            return Misc.align_up(n, SIMPLE2_BLOCK_SIZE)
        elif PakCrypto._is_sm4_method(encryption_method):
            return Misc.align_up(n, SM4.block_length()) if SM4 else n
        else:
            return n
            
    @staticmethod
    def encrypt_block(plaintext, file: PurePath, encryption_method: int) -> bytes:
        if PakCrypto._is_simple1_method(encryption_method):
            return PakCrypto._encrypt_simple1(plaintext)
        elif PakCrypto._is_simple2_method(encryption_method):
            padded_plaintext = pad(plaintext, SIMPLE2_BLOCK_SIZE)
            return PakCrypto._encrypt_simple2(padded_plaintext)
        elif PakCrypto._is_sm4_method(encryption_method):
            return PakCrypto._encrypt_sm4(plaintext, file, encryption_method)
        else:
            return plaintext

    @staticmethod
    def decrypt_block(ciphertext, file: PurePath, encryption_method: int) -> bytes:
        if PakCrypto._is_simple1_method(encryption_method):
            return PakCrypto._decrypt_simple1(ciphertext)
        elif PakCrypto._is_simple2_method(encryption_method):
            return PakCrypto._decrypt_simple2(ciphertext)
        elif PakCrypto._is_sm4_method(encryption_method):
            return PakCrypto._decrypt_sm4(ciphertext, file, encryption_method)
        elif encryption_method == 0:
            return ciphertext
        else:
            return ciphertext
            
    @staticmethod
    @lru_cache(maxsize=33)
    def generate_block_indices(n: int, encryption_method: int) -> list[int]:
        # 🔥 FIX: Safety check for n
        if not n or n <= 0:
            return []
        
        if not PakCrypto._is_sm4_method(encryption_method):
            return list(range(n))

        try:
            permutation = []
            lcg = PakCrypto._LCG(n)
            while len(permutation) != n:
                x = lcg.next() % n
                if x not in permutation:
                    permutation.append(x)

            inverse = [0] * len(permutation)
            for i, x in enumerate(permutation):
                inverse[x] = i

            return inverse
        except Exception as e:
            return list(range(n))

    @staticmethod
    def stat():
        pass


class PakCompression:
    @staticmethod
    @lru_cache(maxsize=33)
    def _zstd_decompressor(dict_data: bytes | None) -> ZstdDecompressor:
        if not ZstdDecompressor:
            return None
        dict_obj = ZstdCompressionDict(dict_data, DICT_TYPE_AUTO) if dict_data else None
        return ZstdDecompressor(dict_obj)

    @staticmethod
    @lru_cache(maxsize=128) 
    def _zstd_compressor(dict_data: bytes | None, level: int) -> ZstdCompressor:
        if not ZstdCompressor:
            return None
        dict_obj = ZstdCompressionDict(dict_data, DICT_TYPE_AUTO) if dict_data else None
        return ZstdCompressor(level=level, dict_data=dict_obj)

    @staticmethod
    def decompress_block(block, dict_data: bytes | None, compression_method: int) -> bytes:
        try:
            if compression_method == CM_ZLIB:
                return zlib.decompress(block)
            elif compression_method == CM_ZSTD or compression_method == CM_ZSTD_DICT:
                if not ZstdDecompressor:
                    return block
                if compression_method != CM_ZSTD_DICT:
                    dict_data = None
                decomp = PakCompression._zstd_decompressor(dict_data)
                return decomp.decompress(block) if decomp else block
            else:
                return block
        except Exception as e:
            return block

    @staticmethod
    def compress_block(block, dict_data: bytes | None, compression_method: int, level: int | None = None) -> bytes:
        try:
            if compression_method == CM_ZLIB:
                use_level = level if level is not None else 9
                return zlib.compress(block, level=use_level)
            elif compression_method == CM_ZSTD or compression_method == CM_ZSTD_DICT:
                if not ZstdCompressor:
                    return block
                use_level = level if level is not None else 22
                if compression_method != CM_ZSTD_DICT:
                    dict_data = None
                comp = PakCompression._zstd_compressor(dict_data, use_level)
                return comp.compress(block) if comp else block
            else:
                return block
        except Exception as e:
            return block


class CompressionFinder:
    ZLIB_LEVELS_TO_TRY = list(range(9, 0, -1))
    ZSTD_LEVELS_TO_TRY = list(range(22, 0, -1)) + list(range(-1, -8, -1))

    @staticmethod
    def find_best_level(
        uncompressed_chunk: bytes, 
        original_compressed_size: int, 
        dict_data: bytes | None, 
        compression_method: int
    ) -> (int | None, int):
        
        levels_to_try = []
        default_level = 9
        if compression_method == CM_ZLIB:
            levels_to_try = CompressionFinder.ZLIB_LEVELS_TO_TRY
            default_level = 9
        elif compression_method in [CM_ZSTD, CM_ZSTD_DICT]:
            levels_to_try = CompressionFinder.ZSTD_LEVELS_TO_TRY
            default_level = 22
        else:
            return None, len(uncompressed_chunk)

        best_fit_level = None
        closest_size_so_far = -1

        for level in levels_to_try:
            compressed_data = PakCompression.compress_block(uncompressed_chunk, dict_data, compression_method, level=level)
            current_size = len(compressed_data)

            if original_compressed_size >= current_size > closest_size_so_far:
                closest_size_so_far = current_size
                best_fit_level = level
                if current_size == original_compressed_size:
                    break
        
        if best_fit_level is not None:
            return best_fit_level, closest_size_so_far

        final_compressed = PakCompression.compress_block(uncompressed_chunk, dict_data, compression_method, level=default_level)
        return default_level, len(final_compressed)


class TencentPakFile:
    def __init__(self, file_path: PurePath, is_od=False):
        self._file_path = file_path
        try:
            with open(file_path, 'rb') as file:
                self._file_content = memoryview(file.read())
        except Exception as e:
            console.print(f"{RED}❌ Failed to read file: {file_path}{RESET}")
            raise

        self._is_od = is_od
        self._mount_point = PurePath()
        self._is_zstd_with_dict = 'zsdic' in str(self._file_path).lower()
        self._zstd_dict = None
        self._files: list[TencentPakEntry] = []
        self._index: dict[PurePath, dict[str, TencentPakEntry]] = {}
        self._pak_info = TencentPakInfo(self._file_content, PakCrypto.zuc_keystream())

        self._verify_stem_hash()
        self._tencent_load_index()

    def _verify_stem_hash(self) -> None:
        if not self._is_od and self._pak_info.version >= 9:
            try:
                assert self._pak_info.stem_hash == zlib.crc32(self._file_path.stem.encode('utf-32le'))
            except:
                pass

    def _tencent_load_index(self) -> None:
        try:
            index_data = self._file_content[self._pak_info.index_offset:][:self._pak_info.index_size]

            if self._pak_info.index_encrypted:
                index_data = PakCrypto.decrypt_index(index_data, self._pak_info)
            else:
                index_data = index_data

            self._verify_index_hash(index_data)
            self._load_index(index_data)
        except Exception as e:
            console.print(f"{YELLOW}⚠ Index loading error: {e}{RESET}")

    def _verify_index_hash(self, index_data) -> None:
        expected_hash = self._pak_info.index_hash
        try:
            if not self._is_od and self._pak_info.version >= 8:
                assert expected_hash == PakCrypto.rsa_extract(self._pak_info.packed_index_hash, RSA_MOD_2)
            assert expected_hash == SHA1.new(index_data).digest()
        except:
            pass

    @staticmethod
    def _construct_mount_point(mount_point: str) -> PurePath:
        result = PurePath()
        for part in PurePath(mount_point).parts:
            if part != '..':
                result /= part
        return result

    def _peek_content(self, offset: int, size: int, encryption_method: int) -> memoryview:
        try:
            size = PakCrypto.align_encrypted_content_size(size, encryption_method)
            if offset + size > len(self._file_content):
                return memoryview(b'')
            return self._file_content[offset:][:size]
        except:
            return memoryview(b'')

    def _peek_block_content(self, block: PakCompressedBlock, encryption_method: int) -> memoryview:
        try:
            size = PakCrypto.align_encrypted_content_size(block.end - block.start, encryption_method)
            if block.start + size > len(self._file_content):
                return memoryview(b'')
            return self._file_content[block.start:][:size]
        except:
            return memoryview(b'')

    def _construct_zstd_dict(self, dict_entry: TencentPakEntry) -> None:
        assert not self._zstd_dict
        assert not dict_entry.encrypted
        assert dict_entry.compression_method == CM_NONE

        try:
            reader = Reader(self._peek_content(dict_entry.offset, dict_entry.size, 0))

            dict_size = reader.u8()
            _ = reader.u4()
            assert dict_size == reader.u4()
            dict_data = reader.s(dict_size)
            self._zstd_dict = dict_data
        except Exception as e:
            console.print(f"{YELLOW}⚠ Failed to construct zstd dict: {e}{RESET}")

    def _load_index(self, index_data) -> None:
        if self._pak_info.version <= 10:
            console.print(f"{YELLOW}⚠ Warning: This pak version is very old and may not be fully supported.{RESET}")

        try:
            reader = Reader(index_data)
            self._mount_point = self._construct_mount_point(reader.string())
            num_files = reader.u4()
            self._files = []
            for _ in range(num_files):
                try:
                    self._files.append(TencentPakEntry(reader, self._pak_info.version))
                except Exception as e:
                    continue

            try:
                num_dirs = reader.u8()
                for _ in range(num_dirs):
                    try:
                        dir_path = PurePath(reader.string())
                        num_files_in_dir = reader.u8()
                        e = {}
                        for _ in range(num_files_in_dir):
                            try:
                                filename = reader.string()
                                file_index = ~reader.i4()
                                if 0 <= file_index < len(self._files):
                                    e[filename] = self._files[file_index]
                            except:
                                continue

                        if self._is_zstd_with_dict and dir_path.name == 'zstddic':
                            assert len(e) == 1
                            self._construct_zstd_dict(e[[*e.keys()][0]])
                            continue
                        self._index.update({PurePath(dir_path): e})
                    except:
                        continue
            except struct.error:
                console.print(f"{YELLOW}⚠ Directory reading ended, possibly due to outdated pak format.{RESET}")
        except Exception as e:
            console.print(f"{RED}❌ Failed to load index: {e}{RESET}")

    def _get_method_str(self, method_int, is_encryption):
        if is_encryption:
            if PakCrypto._is_simple1_method(method_int):
                return 'SIMPLE1'
            else:
                if PakCrypto._is_simple2_method(method_int):
                    return 'SIMPLE2'
                else:
                    if PakCrypto._is_sm4_method(method_int):
                        return f'''SM4 (Type {method_int})'''
                    else:
                        if method_int == 0:
                            return 'NONE'
                        else:
                            return 'UNKNOWN'
        else:
            if method_int == CM_NONE:
                return 'NONE'
            else:
                if method_int == CM_ZLIB:
                    return 'ZLIB'
                else:
                    if method_int == CM_ZSTD:
                        return 'ZSTD'
                    else:
                        if method_int == CM_ZSTD_DICT:
                            return 'ZSTD_DICT'
                        else:
                            return 'UNKNOWN'

    def _write_to_disk(self, file_path: Path, entry: TencentPakEntry) -> None:
        encryption_method = entry.encryption_method
        compression_method = entry.compression_method
        enc_str = self._get_method_str(encryption_method, True)
        comp_str = self._get_method_str(compression_method, False)
        console.print(f'''[bold cyan]→ Extracting file[/] [white]{file_path.name}[/] [cyan][{comp_str}/{enc_str}][/]''')
        try:
            with open(file_path, 'wb') as file:
                if compression_method == CM_NONE:
                    data = self._peek_content(entry.offset, entry.size, encryption_method)
                    if entry.encrypted and data:
                        data = PakCrypto.decrypt_block(bytes(data), file_path, encryption_method)
                    file.write(data if data else b'')
                    return

                # 🔥 FIX: Handle compressed blocks safely
                if not hasattr(entry, 'compressed_blocks') or not entry.compressed_blocks:
                    data = self._peek_content(entry.offset, entry.size, encryption_method)
                    if entry.encrypted and data:
                        data = PakCrypto.decrypt_block(bytes(data), file_path, encryption_method)
                    file.write(data if data else b'')
                    return

                # 🔥 FIX: Generate block indices safely
                indices = PakCrypto.generate_block_indices(len(entry.compressed_blocks), encryption_method)
                if not indices:
                    data = self._peek_content(entry.offset, entry.size, encryption_method)
                    if entry.encrypted and data:
                        data = PakCrypto.decrypt_block(bytes(data), file_path, encryption_method)
                    file.write(data if data else b'')
                    return

                decrypted_uncompressed_data = bytearray()
                for x in indices:
                    if x >= len(entry.compressed_blocks):
                        continue

                    data = self._peek_block_content(entry.compressed_blocks[x], encryption_method)
                    if not data:
                        continue

                    if entry.encrypted:
                        try:
                            data = PakCrypto.decrypt_block(bytes(data), file_path, encryption_method)
                        except Exception as e:
                            continue

                    if not data:
                        continue

                    try:
                        decompressed_data = PakCompression.decompress_block(bytes(data), self._zstd_dict, compression_method)
                        decrypted_uncompressed_data.extend(decompressed_data)
                    except Exception as e:
                        decrypted_uncompressed_data.extend(data)

                file.write(decrypted_uncompressed_data[:entry.uncompressed_size])

        except Exception as e:
            console.print(f'''[yellow][!] Decompression failed:[/] {file_path.name}''')
            console.print(f'''[dim]Reason: {e}[/dim]''')

    def dump(self, out_path: Path) -> None:
        '''Unpack PAK file to output directory - From 3.py'''
        out_path = out_path / self._mount_point
        out_path.mkdir(parents=True, exist_ok=True)
        console.print(f'''[bold green]STARTING UNPACK:[/] [cyan]{self._file_path.name}[/] → [bold cyan]{out_path}[/]''')
        for dir_path, dir_content in self._index.items():
            current_out_path = out_path / dir_path
            current_out_path.mkdir(parents=True, exist_ok=True)
            for file_name, entry in dir_content.items():
                self._write_to_disk(current_out_path / file_name, entry)

        console.print(f'''[bold green]SUCCESS:[/] Successfully extracted [cyan]{self._file_path.name}[/] to [bold cyan]{out_path}[/]''')




    # ========== REPACK FUNCTIONALITY ==========

    def repack(self, repack_dir: PurePath, target_pak_path: Path):
        console.print(f"\n[bold green]STARTING REPACK PROCESS:[/] [cyan]{target_pak_path.name}[/]")

        repack_base_path = repack_dir / self._mount_point

        try:
            with open(target_pak_path, 'r+b') as target_file:
                for dir_path, dir_content in self._index.items():
                    for file_name, entry in dir_content.items():
                        modified_file_path = repack_base_path / dir_path / file_name

                        if not modified_file_path.exists():
                            continue

                        enc_str = self._get_method_str(entry.encryption_method, True)
                        comp_str = self._get_method_str(entry.compression_method, False)
                        console.print(
                            f"\n[bold yellow]-> REPACKING FILE:[/] [yellow]{file_name}[/] [dim yellow][{comp_str}/{enc_str}][/]"
                        )

                        try:
                            with open(modified_file_path, 'rb') as f_modified:
                                modified_data = f_modified.read()
                        except Exception as e:
                            console.print(
                                f"[bold red]    ERROR processing[/] [cyan]{file_name}[/]: [red]{e}[/]"
                            )
                            continue

                        if entry.compression_method == CM_NONE:
                            data_to_write = modified_data
                            if entry.encrypted:
                                data_to_write = PakCrypto.encrypt_block(modified_data, modified_file_path, entry.encryption_method)

                            if len(data_to_write) > entry.size:
                                console.print(
                                    f"{Fore.RED}    ERROR: File became too large after processing: {file_name}{Fore.RESET}"
                                )
                                continue

                            target_file.seek(entry.offset)
                            target_file.write(data_to_write)
                            console.print(
                                f"{Fore.GREEN}    SUCCESS: {file_name} repacked successfully{Fore.RESET}"
                            )

                        else:
                            if not hasattr(entry, 'compressed_blocks') or not entry.compressed_blocks:
                                continue

                            block_indices = PakCrypto.generate_block_indices(len(entry.compressed_blocks), entry.encryption_method)
                            if not block_indices:
                                continue

                            uncompressed_offset = 0
                            blocks_skipped = 0

                            for i, block_index in enumerate(block_indices):
                                if block_index >= len(entry.compressed_blocks):
                                    continue

                                block_info = entry.compressed_blocks[block_index]
                                chunk_size = entry.compression_block_size

                                uncompressed_chunk = modified_data[uncompressed_offset : uncompressed_offset + chunk_size]
                                uncompressed_offset += chunk_size

                                if not uncompressed_chunk:
                                    break

                                compressed_chunk = b''
                                original_compressed_space = block_info.end - block_info.start

                                if entry.compression_method == CM_ZLIB:
                                    compressed_chunk = PakCompression.compress_block(
                                        uncompressed_chunk, self._zstd_dict, entry.compression_method, level=9
                                    )
                                else:
                                    best_level, _ = CompressionFinder.find_best_level(
                                        uncompressed_chunk, original_compressed_space, self._zstd_dict, entry.compression_method
                                    )
                                    compressed_chunk = PakCompression.compress_block(
                                        uncompressed_chunk, self._zstd_dict, entry.compression_method, level=best_level
                                    )

                                # Unknown compression method would be handled above; if we reach here, it's known.
                                data_to_write = compressed_chunk
                                if entry.encrypted:
                                    data_to_write = PakCrypto.encrypt_block(data_to_write, modified_file_path, entry.encryption_method)

                                final_target_space = PakCrypto.align_encrypted_content_size(original_compressed_space, entry.encryption_method)

                                if len(data_to_write) > final_target_space:
                                    console.print(
                                        f"[bold yellow]    ⚠ WARNING:[/] Block [cyan][{i}][/] too large "
                                        f"([white]{len(data_to_write)}[/] > [white]{final_target_space}[/]), [yellow]skipping[/]"
                                    )
                                    blocks_skipped += 1
                                    continue

                                target_file.seek(block_info.start)
                                target_file.write(data_to_write)
                                if len(data_to_write) < final_target_space:
                                    padding = b'\x00' * (final_target_space - len(data_to_write))
                                    target_file.write(padding)

                            if blocks_skipped > 0:
                                console.print(
                                    f"[bold yellow]PARTIAL SUCCESS:[/] [cyan]{file_name}[/] [yellow](Some Blocks Skipped)[/]"
                                )
                            else:
                                console.print(
                                    f"[bold green]    SUCCESS:[/] [cyan]{file_name}[/] [green]Fully Repacked[/]"
                                )

        except Exception as e:
            console.print(f"[bold red]Critical error during repack:[/] {e}")
   
#================ FOLDERS CREATER ===============
def create_folder_structure() -> bool:
  '''Create the required folder structure if not exists. Returns False if already created, True if newly created.'''
  
  is_new = False

  if not BASE_DIR.exists():
    BASE_DIR.mkdir(parents=True, exist_ok=True)
  #  console.print(Panel(f'''[green]✅ Created main tool directory: {BASE_DIR}[/green]''', title='Folder Setup', border_style='green'))
    is_new = True

  for main_folder, sub_folders in FOLDER_STRUCTURE.items():
    folder_path = BASE_DIR / main_folder

    if not folder_path.exists():
      folder_path.mkdir(parents=True, exist_ok=True)
  #    console.print(f'''[cyan]📁 Created folder: {main_folder}[/cyan]''')
      is_new = True

    for sub_folder in sub_folders:
      sub_path = folder_path / sub_folder

      if not sub_path.exists():
        sub_path.mkdir(parents=True, exist_ok=True)
     #   console.print(f'''[cyan]   └── Created subfolder: {sub_folder}[/cyan]''')
        is_new = True

  for main_folder in FOLDER_STRUCTURE.keys():
    if main_folder == 'ANTIRESET':
      continue

    compare_dir = BASE_DIR / main_folder / 'COMPARE_DAT'

    for sub_folder in ('Original_PAK', 'Modded_PAK', 'Modified_Files'):
      sub_path = compare_dir / sub_folder

      if not sub_path.exists():
        sub_path.mkdir(parents=True, exist_ok=True)
        is_new = True

  for _enc_path in (
    BASE_DIR / 'ENC_DEC' / 'NORMAL_ENC' / 'INPUT',
    BASE_DIR / 'ENC_DEC' / 'NORMAL_ENC' / 'OUTPUT',
    BASE_DIR / 'ENC_DEC' / 'CUSTOM_ENC' / 'INPUT',
    BASE_DIR / 'ENC_DEC' / 'CUSTOM_ENC' / 'OUTPUT',
    BASE_DIR / 'ENC_DEC' / 'DECRYPT' / 'INPUT',
    BASE_DIR / 'ENC_DEC' / 'DECRYPT' / 'OUTPUT',
    BASE_DIR / 'ENC_DEC' / 'PADDING' / 'INPUT',
    BASE_DIR / 'ENC_DEC' / 'PADDING' / 'OUTPUT'
  ):
    if not _enc_path.exists():
      _enc_path.mkdir(parents=True, exist_ok=True)
  for _auto_path in (
    BASE_DIR / 'AUTOCONFIGRATION' / 'AIMBOT' / 'INPUT',
    BASE_DIR / 'AUTOCONFIGRATION' / 'AIMBOT' / 'OUTPUT',
    BASE_DIR / 'AUTOCONFIGRATION' / 'MAGIC_BULLET' / 'INPUT',
    BASE_DIR / 'AUTOCONFIGRATION' / 'MAGIC_BULLET' / 'OUTPUT',
    BASE_DIR / 'AUTOCONFIGRATION' / 'NO_RECOIL' / 'INPUT',
    BASE_DIR / 'AUTOCONFIGRATION' / 'NO_RECOIL' / 'OUTPUT',
    BASE_DIR / 'AUTOCONFIGRATION' / 'ANTINA' / 'INPUT',
    BASE_DIR / 'AUTOCONFIGRATION' / 'ANTINA' / 'OUTPUT',
    BASE_DIR / 'AUTOCONFIGRATION' / 'HEADSHOT' / 'INPUT',
    BASE_DIR / 'AUTOCONFIGRATION' / 'HEADSHOT' / 'OUTPUT',
    BASE_DIR / 'AUTOCONFIGRATION' / 'FAST_MOVEMENT' / 'INPUT',
    BASE_DIR / 'AUTOCONFIGRATION' / 'FAST_MOVEMENT' / 'OUTPUT',
    BASE_DIR / 'AUTOCONFIGRATION' / 'SMALL_SCOPE' / 'INPUT',
    BASE_DIR / 'AUTOCONFIGRATION' / 'SMALL_SCOPE' / 'OUTPUT',
    BASE_DIR / 'AUTOCONFIGRATION' / 'FAST_PARACHUTE' / 'INPUT',
    BASE_DIR / 'AUTOCONFIGRATION' / 'FAST_PARACHUTE' / 'OUTPUT',
    BASE_DIR / 'AUTOCONFIGRATION' / 'IPAD_VIEW' / 'INPUT',
    BASE_DIR / 'AUTOCONFIGRATION' / 'IPAD_VIEW' / 'OUTPUT',
    BASE_DIR / 'AUTOCONFIGRATION' / 'CREDIT_EDITOR' / 'INPUT',
    BASE_DIR / 'AUTOCONFIGRATION' / 'CREDIT_EDITOR' / 'OUTPUT',
    BASE_DIR / 'AUTOCONFIGRATION' / 'AUTO_SNIPER' / 'INPUT',
    BASE_DIR / 'AUTOCONFIGRATION' / 'AUTO_SNIPER' / 'OUTPUT',
    BASE_DIR / 'AUTOCONFIGRATION' / 'AUTO_SHOTGUN' / 'INPUT',
    BASE_DIR / 'AUTOCONFIGRATION' / 'AUTO_SHOTGUN' / 'OUTPUT',
    BASE_DIR / 'AUTOCONFIGRATION' / 'Y-HITEFFECT' / 'INPUT',
    BASE_DIR / 'AUTOCONFIGRATION' / 'Y-HITEFFECT' / 'OUTPUT',
    BASE_DIR / 'AUTOCONFIGRATION' / 'NO_SHAKE' / 'INPUT',
    BASE_DIR / 'AUTOCONFIGRATION' / 'NO_SHAKE' / 'OUTPUT',
    BASE_DIR / 'AUTOCONFIGRATION' / 'WHITE_BODY' / 'INPUT',
    BASE_DIR / 'AUTOCONFIGRATION' / 'WHITE_BODY' / 'OUTPUT',
    BASE_DIR / 'AUTOCONFIGRATION' / 'NO_GRASS' / 'INPUT',
    BASE_DIR / 'AUTOCONFIGRATION' / 'NO_GRASS' / 'OUTPUT',
    BASE_DIR / 'AUTOCONFIGRATION' / 'FAST_WEAPON_SWITCH' / 'INPUT',
    BASE_DIR / 'AUTOCONFIGRATION' / 'FAST_WEAPON_SWITCH' / 'OUTPUT',
    BASE_DIR / 'AUTOCONFIGRATION' / 'LONG_JUMP' / 'INPUT',
    BASE_DIR / 'AUTOCONFIGRATION' / 'LONG_JUMP' / 'OUTPUT'
  ):
    if not _auto_path.exists():
      _auto_path.mkdir(parents=True, exist_ok=True)
      is_new = True

#  console.print(Panel(f'''[green]✅ Folder structure created/verified in: {BASE_DIR}[/green]''', title='Setup Complete', border_style='green'))

  return is_new

def clear_screen():
  '''Clear the console screen.'''
  if os.name == 'nt':
    os.system('cls')
    return None
  else:
    __CHAOS_PY_NO_FUNC_ERR__('clear')
    return None


#=============== UNPACK FUNCTION ==============
def get_pak_files(folder_type: str) -> list[Path]:
    '''Get list of .pak files in the INPUT folder for the given type.'''
    input_dir = BASE_DIR / folder_type / 'INPUT'
    
    if not input_dir.exists():
        return []
    
    return list(input_dir.glob('*.pak'))


def select_pak_file_PRO(folder_type: str, title: str) -> Path | list[Path] | None:
    '''Show list of .pak files and let user select one or multiple.'''
    
    pak_files = get_pak_files(folder_type)
    
    if not pak_files:
        console.print(
            Panel(
                f"[red]❌ No .pak files found in {BASE_DIR / folder_type / 'INPUT'}![/red]\n"
                "[cyan]💡 Please place your .pak files in the INPUT folder.[/cyan]",
                title="Error",
                border_style="red"
            )
        )
        return None

    table = Table(title=title, box=box.SIMPLE, style="cyan")
    table.add_column("No.", style="cyan", justify="center")
    table.add_column("File Name", style="white")
    table.add_column("Size", style="yellow")

    for i, pak_file in enumerate(pak_files, 1):
        size = pak_file.stat().st_size

        if size >= 1048576:
            size_str = f"{size / 1048576:.1f} MB"
        else:
            size_str = f"{size / 1024:.1f} KB"

        table.add_row(str(i), pak_file.name, size_str)

    back_number = len(pak_files) + 1
    table.add_row(str(back_number), "Back to Menu", "")
    console.print(table)

    console.print(f"[dim cyan]💡To unpack specific file (1,2) enter[/dim cyan]")

    try:
        raw = Prompt.ask(
            f"[white]Select file (1-{back_number})[/white]",
            console=console
        ).strip()

        # Back option — single number matching back_number
        if raw == str(back_number):
            return None

        # Parse comma-separated input
        parts = [p.strip() for p in raw.split(',')]
        chosen = []
        invalid = []

        for part in parts:
            if not part.isdigit():
                invalid.append(part)
                continue
            num = int(part)
            if num == back_number:
                return None  # Back entered inside multi-select
            if 1 <= num <= len(pak_files):
                if num not in chosen:  # Deduplicate
                    chosen.append(num)
            else:
                invalid.append(part)

        if invalid:
            console.print(
                Panel(
                    f"[yellow]⚠️ Ignored invalid entries: {', '.join(invalid)}[/yellow]",
                    border_style="yellow"
                )
            )

        if not chosen:
            console.print(
                Panel(
                    "[red]❌ Invalid selection[/red]",
                    title="Error",
                    border_style="red"
                )
            )
            return None

        # Single file → return Path (same as before)
        if len(chosen) == 1:
            return pak_files[chosen[0] - 1]

        # Multiple files → return list
        selected = [pak_files[i - 1] for i in chosen]
        
        return selected

    except ValueError:
        console.print(
            Panel(
                "[red]❌ Invalid input[/red]",
                title="Error",
                border_style="red"
            )
        )
        return None
        
def select_pak_file(folder_type: str, title: str) -> Path | None:
    '''Show list of .pak files and let user select one.'''
    
    pak_files = get_pak_files(folder_type)
    
    if not pak_files:
        console.print(
            Panel(
                f"[red]❌ No .pak files found in {BASE_DIR / folder_type / 'INPUT'}![/red]\n"
                "[cyan]💡 Please place your .pak files in the INPUT folder.[/cyan]",
                title="Error",
                border_style="red"
            )
        )
        return None

    table = Table(title=title, box=box.SIMPLE, style="cyan")
    table.add_column("No.", style="cyan", justify="center")
    table.add_column("File Name", style="white")
    table.add_column("Size", style="yellow")

    for i, pak_file in enumerate(pak_files, 1):
        size = pak_file.stat().st_size

        # Fixed boundary condition (>= instead of >)
        if size >= 1048576:
            size_str = f"{size / 1048576:.1f} MB"
        else:
            size_str = f"{size / 1024:.1f} KB"

        table.add_row(str(i), pak_file.name, size_str)

    table.add_row(str(len(pak_files) + 1), "Back to Menu", "")
    console.print(table)

    try:
        choice = int(
            Prompt.ask(
                f"[white]Select file (1-{len(pak_files) + 1})[/white]",
                console=console
            )
        )

        # Back option
        if choice == len(pak_files) + 1:
            return None

        # Valid selection
        if 1 <= choice <= len(pak_files):
            return pak_files[choice - 1]

        # Invalid number
        console.print(
            Panel(
                "[red]❌ Invalid selection[/red]",
                title="Error",
                border_style="red"
            )
        )
        return None

    except ValueError:
        console.print(
            Panel(
                "[red]❌ Invalid input[/red]",
                title="Error",
                border_style="red"
            )
        )
        return None
        

# ================================ HANDLE UNPACK =============================================
import os
import shutil
import threading
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor, as_completed

from rich.progress import (
    Progress,
    SpinnerColumn,
    TextColumn,
    BarColumn,
    TimeElapsedColumn,
)

def handle_unpack(folder_type: str, type_name: str):
    """Handle unpack operation for a specific type."""
    result = select_pak_file_PRO(folder_type, f"Unpack {type_name}")
    if not result:
        time.sleep(1.9)
        return None

    # Normalize to list (supports single Path or list of Paths)
    files_to_process = result if isinstance(result, list) else [result]

    console.print(Panel(
        f"[cyan]📦 Unpack Options for: {len(files_to_process)} file(s) selected[/cyan]",
        title="Unpack Mode", border_style="cyan"
    ))
    table = Table(title="Select Unpack Mode", box=box.SIMPLE, style="cyan")
    table.add_column("Option", style="cyan", justify="center")
    table.add_column("Mode", style="white")
    table.add_column("Description", style="yellow")
    table.add_row("1", "📁 Folder Wise Unpack", "Original folder structure maintain karega")
    table.add_row("2", "📄 Only File Unpack", "Sirf files without folders")
    table.add_row("3", "📂 Only Lua File Unpack", "Original folder structure maintain karega")
    console.print(table)

    try:
        unpack_mode = Prompt.ask("[white]Select unpack mode (1-3)[/white]", console=console).strip()
    except KeyboardInterrupt:
        return None

    if unpack_mode not in ("1", "2", "3"):
        console.print(Panel("[red]❌ Invalid option[/red]", title="Error", border_style="red"))
        Prompt.ask("[white]Press Enter to continue...[/white]", console=console, default="")
        return None

    # ---------- Loop over every selected file ----------
    for pak_file in files_to_process:

        
        output_folder = BASE_DIR / folder_type / "UNPACKED" / pak_file.stem
        if unpack_mode != "3":
           output_folder.mkdir(parents=True, exist_ok=True)

        # ---------- Option 1: Folder Wise Unpack ----------
        if unpack_mode == "1":
            console.print(Panel(f"[blue]📁 Folder Wise Unpacking: {pak_file.name}[/blue]", title="Unpacking", border_style="blue"))
            try:
                is_od_pack = folder_type == "OD_PAK"
                pak_instance = TencentPakFile(pak_file, is_od=is_od_pack)

                base = output_folder / pak_instance._mount_point
                base.mkdir(parents=True, exist_ok=True)

                total_files = sum(
                    1 for dir_content in pak_instance._index.values()
                    for fname in dir_content
                    if not fname.lower().endswith('.lua')
                )

                if total_files > 0:
                    try:
                        with Progress(
                            SpinnerColumn(),
                            TextColumn('[progress.description]{task.description}'),
                            BarColumn(),
                            TextColumn("🌌 {task.completed}/{task.total} files"),
                            TextColumn('[progress.percentage]{task.percentage:>3.0f}%'),
                            TimeElapsedColumn(),
                            console=console
                        ) as progress:
                            task = progress.add_task('[cyan]📁 Extracting..[/cyan]', total=total_files)
                            count = 0
                            for dir_path, dir_content in pak_instance._index.items():
                                for file_name, entry in dir_content.items():
                                    if file_name.lower().endswith('.lua'):
                                        continue
                                    target = base / dir_path / file_name
                                    target.parent.mkdir(parents=True, exist_ok=True)
                                    pak_instance._write_to_disk(target, entry)
                                    count += 1
                                    progress.update(task, advance=1)
                    except KeyboardInterrupt:
                        console.print(Panel("[yellow]⚠ Extraction cancelled by user (Ctrl+C)[/yellow]", title="Aborted", border_style="yellow"))
                        Prompt.ask("[white]Press Enter to continue...[/white]", console=console, default="")
                        shutil.rmtree(output_folder, ignore_errors=True)
                        return None
                else:
                    count = 0

                console.print(Panel(
                    f"[green]✅ Folder Wise Unpack complete![/green]\n"
                    f"[cyan]📁 Files extracted to: {output_folder}[/cyan]\n"
                    f"[yellow]💡 Original folder structure maintained[/yellow]\n"
                    f"[yellow]⚡ extracted {count} non‑lua file(s)[/yellow]",
                    title="Success", border_style="green"))
            except Exception as e:
                console.print(Panel(f"[red]❌ Unpack failed: {e}[/red]", title="Error", border_style="red"))

        # ---------- Option 2: Only File Unpack ----------
        elif unpack_mode == "2":
            console.print(Panel(f"[blue]📄 Only File Unpacking: {pak_file.name}[/blue]", title="Unpacking", border_style="blue"))
            temp_folder = output_folder / "temp"
            try:
                is_od_pack = folder_type == "OD_PAK"
                pak_instance = TencentPakFile(pak_file, is_od=is_od_pack)
                temp_folder.mkdir(parents=True, exist_ok=True)

                base = temp_folder / pak_instance._mount_point
                base.mkdir(parents=True, exist_ok=True)

                total_files = sum(
                    1 for dir_content in pak_instance._index.values()
                    for fname in dir_content
                    if not fname.lower().endswith('.lua')
                )

                # Phase 1: Extract
                if total_files > 0:
                    try:
                        with Progress(
                            SpinnerColumn(),
                            TextColumn('[progress.description]{task.description}'),
                            BarColumn(),
                            TextColumn("🌠 {task.completed}/{task.total} files"),
                            TextColumn('[progress.percentage]{task.percentage:>3.0f}%'),
                            TimeElapsedColumn(),
                            console=console
                        ) as progress:
                            task_extract = progress.add_task('[cyan]🗂️ Extracting..[/cyan]', total=total_files)
                            for dir_path, dir_content in pak_instance._index.items():
                                for file_name, entry in dir_content.items():
                                    if file_name.lower().endswith('.lua'):
                                        continue
                                    target = base / dir_path / file_name
                                    target.parent.mkdir(parents=True, exist_ok=True)
                                    pak_instance._write_to_disk(target, entry)
                                    progress.update(task_extract, advance=1)
                    except KeyboardInterrupt:
                        console.print(Panel("[yellow]⚠ Extraction cancelled by user (Ctrl+C)[/yellow]", title="Aborted", border_style="yellow"))
                        Prompt.ask("[white]Press Enter to continue...[/white]", console=console, default="")
                        shutil.rmtree(output_folder, ignore_errors=True)
                        return None

                # Phase 2: Move files
                console.print("[cyan]🔄 Moving files to single folder...[/cyan]")
                all_files = []
                for root, dirs, files in os.walk(temp_folder):
                    for file in files:
                        all_files.append(Path(root) / file)

                moved_count = 0
                errors = []
                errors_lock = threading.Lock()

                def move_file(file_path: Path):
                    new_path = output_folder / file_path.name
                    counter = 1
                    while new_path.exists():
                        new_path = output_folder / f"{file_path.stem}_{counter}{file_path.suffix}"
                        counter += 1
                    try:
                        shutil.move(str(file_path), str(new_path))
                    except Exception as e:
                        with errors_lock:
                            errors.append((file_path.name, str(e)))

                max_workers = min(8, os.cpu_count() or 4)
                if all_files:
                    try:
                        with Progress(
                            SpinnerColumn(),
                            TextColumn('[progress.description]{task.description}'),
                            BarColumn(),
                            TextColumn("🎇 {task.completed}/{task.total} files"),
                            TextColumn('[progress.percentage]{task.percentage:>3.0f}%'),
                            TimeElapsedColumn(),
                            console=console
                        ) as progress:
                            task_move = progress.add_task('[cyan]🚚 Moving files...[/cyan]', total=len(all_files))
                            with ThreadPoolExecutor(max_workers=max_workers) as executor:
                                futures = [executor.submit(move_file, f) for f in all_files]
                                for future in as_completed(futures):
                                    try:
                                        future.result()
                                    except Exception as ex:
                                        with errors_lock:
                                            errors.append(("unknown", str(ex)))
                                    finally:
                                        progress.update(task_move, advance=1)
                    except KeyboardInterrupt:
                        console.print(Panel("[yellow]⚠ Moving cancelled by user (Ctrl+C)[/yellow]", title="Aborted", border_style="yellow"))
                        Prompt.ask("[white]Press Enter to continue...[/white]", console=console, default="")
                        shutil.rmtree(temp_folder, ignore_errors=True)
                        return None

                    moved_count = len(all_files) - len(errors)
                    for fname, err in errors:
                        console.print(f"[yellow]⚠ Could not move {fname}: {err}[/yellow]")

                console.print(Panel(
                    f"[green]✅ Only File Unpack complete![/green]\n"
                    f"[cyan]📄 Files successfully moved: {moved_count}[/cyan]\n"
                    f"[cyan]📁 All files in: {output_folder}[/cyan]\n"
                    f"[yellow]💡 No subdirectories, all files in single folder[/yellow]",
                    title="Success", border_style="green"))
            except Exception as e:
                console.print(Panel(f"[red]❌ Unpack failed: {e}[/red]", title="Error", border_style="red"))
            finally:
                if temp_folder.exists():
                    shutil.rmtree(temp_folder, ignore_errors=True)

        # ---------- Option 3: Only Lua File Unpack (FIXED) ----------
        elif unpack_mode == "3":
            console.print(Panel(f"[blue]📂 Only Lua File Unpacking: {pak_file.name}[/blue]", title="Unpacking", border_style="blue"))
            try:
                is_od_pack = folder_type == "OD_PAK"
                pak_instance = TencentPakFile(pak_file, is_od=is_od_pack)

                lua_folder = BASE_DIR / folder_type / "UNPACKED" / f"lua_{pak_file.stem}"
                lua_folder.mkdir(parents=True, exist_ok=True)

                total_lua = sum(
                    1 for dir_content in pak_instance._index.values()
                    for fname in dir_content
                    if fname.lower().endswith('.lua')
                )

                if total_lua > 0:
                    try:
                        with Progress(
                            SpinnerColumn(),
                            TextColumn('[progress.description]{task.description}'),
                            BarColumn(),
                            TextColumn("☄️ {task.completed}/{task.total} files"),
                            TextColumn('[progress.percentage]{task.percentage:>3.0f}%'),
                            TimeElapsedColumn(),
                            console=console
                        ) as progress:
                            task = progress.add_task('[cyan]📜 Extracting Lua..[/cyan]', total=total_lua)
                            count = 0
                            for dir_path, dir_content in pak_instance._index.items():
                                for file_name, entry in dir_content.items():
                                    if file_name.lower().endswith('.lua'):
                                      
                                        target = lua_folder / dir_path / file_name
                                        target.parent.mkdir(parents=True, exist_ok=True)
                                        pak_instance._write_to_disk(target, entry)
                                        count += 1
                                        progress.update(task, advance=1)
                    except KeyboardInterrupt:
                        console.print(Panel("[yellow]⚠ Extraction cancelled by user (Ctrl+C)[/yellow]", title="Aborted", border_style="yellow"))
                        Prompt.ask("[white]Press Enter to continue...[/white]", console=console, default="")
                        shutil.rmtree(lua_folder, ignore_errors=True)
                        return None

                    console.print(Panel(
                        f"[green]⚡ Unpacked {count} .lua file(s)![/green]\n"
                        f"[cyan]📁 Files extracted to: {lua_folder}[/cyan]\n"
                        f"[yellow]💡 Original folder structure maintained[/yellow]",
                        title="Success", border_style="green"))
                else:
                    console.print("[yellow](⚠️) No .lua files found in this pack.[/yellow]")
            except Exception as e:
                console.print(Panel(f"[red]❌ Unpack failed: {e}[/red]", title="Error", border_style="red"))

    Prompt.ask("[dim green][✓] Press Enter to continue...[/dim green]", console=console, default="")
    Prompt.ask("[dim green][✓] Press Enter to continue...[/dim green]", console=console, default="")
    return None
#=================== REPACK MENU FUNCTION ==================      
def auto_fix_edited_structure(folder_type: str, pak_file: Path) -> int:
    edited_root = BASE_DIR / folder_type / 'EDITED'
    chunk_pattern = re.compile(r'^(?P<base>.+)_(?P<idx>\d+)(?P<ext>\.[^.]+)$')

    renamed_count = 0
    chunk_renamed_files = []

    # 1. Rename chunked files (_0) inside EDITED -------------------------------
    for f in list(edited_root.rglob('*')):
        if not f.is_file():
            continue
        m = chunk_pattern.match(f.name)
        if not m:
            continue
        if int(m.group('idx')) != 0:
            continue

        clean_name = m.group('base') + m.group('ext')
        clean_path = f.parent / clean_name

        if clean_path.exists():
            console.print(f'''  [dim yellow]↷ Skip rename (exists):[/] {clean_name}''')
            continue

        try:
            f.rename(clean_path)
            console.print(f'''  [magenta]✔ Renamed:[/] [white]{f.name}[/] [dim]→[/] [cyan]{clean_name}[/]''')
            chunk_renamed_files.append(clean_path)
            renamed_count += 1
        except Exception as e:
            console.print(f'''  [red]✗ Rename failed for {f.name}: {e}[/red]''')

    if renamed_count:
        console.print(f'''  [dim green]✔ {renamed_count} chunk-named file(s) renamed to clean format[/dim green]''')

    # 2. Get PAK metadata and build filename → internal path lookup ------------
    try:
        is_od = folder_type == 'OD_PAK'
        pak_inst_tmp = TencentPakFile(pak_file, is_od=is_od)
        mount_point = pak_inst_tmp._mount_point          # Path object

        filename_to_path = {}
        for dir_path, files in pak_inst_tmp._index.items():
            for fname in files:
                if fname not in filename_to_path:
                    internal_path = f"{dir_path}/{fname}" if dir_path else fname
                    filename_to_path[fname] = internal_path

    except Exception as e:
        console.print(f'[red]⚠ Could not open PAK for index reading: {e}[/red]')
        mount_point = ''
        filename_to_path = {}

    mount_point_str = str(mount_point).strip('/\\') if mount_point else ''
    repack_base = edited_root / mount_point_str if mount_point_str else edited_root

    # 3. Loose files at EDITED root -------------------------------------------
    loose_files = [f for f in edited_root.iterdir() if f.is_file()]
    if not loose_files:
        return renamed_count

    console.print(Panel(
        f'''[bold yellow]🔍 AUTO STRUCTURE FIXER (PAK INDEX)[/bold yellow]
[white]{len(loose_files)} loose file(s) detected in EDITED root[/white]
[cyan]Resolving paths from {pak_file.name} internal index...[/cyan]''',
        border_style='yellow', padding=(0, 2)
    ))

    fixed = 0
    skipped = 0
    not_found_list = []

    for loose_file in loose_files:
        fname = loose_file.name
        found_path = filename_to_path.get(fname)

        if not found_path:
            not_found_list.append(fname)
            skipped += 1
            console.print(f'''  [red]✗ Not found in PAK:[/] {fname}''')
            continue

        internal_clean = str(found_path).lstrip('/\\')

        if mount_point_str and internal_clean.lower().startswith(mount_point_str.lower()):
            rel_part = internal_clean[len(mount_point_str):].lstrip('/\\')
            game_rel = Path(rel_part) if rel_part else Path('.')
        else:
            game_rel = Path(internal_clean)

        target_path = repack_base / game_rel
        target_path.parent.mkdir(parents=True, exist_ok=True)

        # 🔥 OVERWRITE LOGIC (instead of skipping) 🔥
        if target_path.exists():
            if target_path.is_file():
                target_path.unlink()  # delete the existing file
                console.print(
                    f'''  [yellow]⚠ Overwriting existing file:[/] [cyan]{game_rel}[/]'''
                )
            else:
                console.print(
                    f'''  [red]✗ Target is a directory (skipping):[/] {game_rel}''')
                skipped += 1
                continue

        # Safety: do nothing if source and target are identical
        if loose_file.resolve() == target_path.resolve():
            console.print(f'''  [dim yellow]↷ Source and target identical:[/] {fname}''')
            skipped += 1
            continue

        try:
            shutil.move(str(loose_file), str(target_path))
            console.print(f'''  [green]✔ Moved:[/] [white]{fname}[/] → [cyan]{game_rel}[/]''')
            fixed += 1
        except Exception as e:
            console.print(f'''  [red]✗ Move failed for {fname}:[/] {e}''')
            skipped += 1

    # 4. Summary --------------------------------------------------------------
    summary_lines = ['[bold green]✅ Auto Fix Complete[/bold green]']
    if renamed_count:
        summary_lines.append(f'''[magenta]Chunk names fixed (_0 removed):[/] {renamed_count}''')
    if fixed:
        summary_lines.append(f'''[green]Folder structure fixed:[/] {fixed}''')
    if skipped:
        summary_lines.append(f'''[yellow]Skipped:[/] {skipped}''')
    if not_found_list:
        summary_lines.append(f'''[red]Not found in PAK:[/] {', '.join(not_found_list)}''')

    console.print(Panel(
        '\n'.join(summary_lines),
        title='🛠 Structure Fixer Report',
        border_style='green' if not not_found_list else 'yellow',
        padding=(0, 2)
    ))

    return renamed_count + fixed
#============= HANDLE REPACK ==============
def handle_repack(folder_type: str, type_name: str):
    '''Handle repack operation for a specific type.'''
    pak_file = select_pak_file(folder_type, f'''Repack {type_name}''')
    if not pak_file:
        time.sleep(1.8)
        return None

    edited_folder = BASE_DIR / folder_type / 'EDITED'
    if not edited_folder.exists() or not any(edited_folder.rglob('*')):
        console.print(Panel('[red]❌ No Any File Found In Edited Folder![/red]\n[cyan]💡 Put Your EDITED Files In EDITED Folder.[/cyan]',
                           title='❌ Error', border_style='red'))
        Prompt.ask('[white]Press Enter to continue...[/white]', console=console, default='')
        return None
    else:
        console.print(Panel(f'''[bold cyan]⚙ NON CHUNK REPACK PIPELINE[/bold cyan]\n[white]PAK:[/] [yellow]{pak_file.name}[/yellow]''',
                            border_style='cyan', padding=(0, 2)))
        console.print('\n[bold cyan]━━━ STEP 1/3 : AUTO STRUCTURE CHECK ━━━[/bold cyan]')
        fixed_count = auto_fix_edited_structure(folder_type, pak_file)
        if fixed_count > 0:
            console.print(f'''[green]✔ {fixed_count} file(s) Automatically Moved To Correct Folder Structure[/green]''')
        else:
            console.print('[dim green]✔ All Files Already in Correct Structure[/dim green]')

        output_pak = BASE_DIR / folder_type / 'REPACKED' / f'''{pak_file.stem}.pak'''
        output_pak.parent.mkdir(parents=True, exist_ok=True)

        console.print('\n[bold cyan]━━━ STEP 2/3 : COPYING BASE PAK ━━━[/bold cyan]')
        try:
            shutil.copy2(pak_file, output_pak)
            console.print(f'''[green]✔ Base PAK copied:[/] [cyan]{output_pak.name}[/cyan]''')
        except Exception as e:
            console.print(Panel(f'''[red]❌ Copy failed: {e}[/red]''', title='Error', border_style='red'))
            Prompt.ask('[white]Press Enter to continue...[/white]', console=console, default='')
            return None

        console.print('\n[bold cyan]━━━ STEP 3/3 : REPACKING ━━━[/bold cyan]')
        try:
            is_od_pack = folder_type == 'OD_PAK'
            pak_instance = TencentPakFile(pak_file, is_od=is_od_pack)
            pak_instance.repack(edited_folder, output_pak)
            console.print(Panel(f'''[bold green]🎉 NON CHUNK REPACK COMPLETE![/bold green]\n[white]Output PAK :[/] [cyan]{output_pak.name}[/cyan]\n[white]Location   :[/] [dim]{output_pak.parent}[/dim]''',
                               title='✅ Success', border_style='green', padding=(1, 2)))
        except Exception as e:
            console.print(Panel(f'''[red]❌ Repack failed: {e}[/red]''', title='Error', border_style='red'))
            #traceback.print_exc()

        Prompt.ask('[white]Press Enter to continue...[/white]', console=console, default='')
        return None
      
#=================== DELETE UNPACK DATA ==================

import subprocess
from pathlib import Path


def handle_clear_data(folder_type: str, type_name: str):
    unpacked_dir = BASE_DIR / folder_type / 'UNPACKED'

    # ===== Safety checks =====
    if not unpacked_dir.exists() or not any(unpacked_dir.iterdir()):
        console.print(f"[yellow]⚠ No unpacked data found for {type_name}[/yellow]")
        time.sleep(1.5)
        return

    folders = [d for d in unpacked_dir.iterdir() if d.is_dir()]
    if not folders:
        console.print("[yellow]⚠ No folders found[/yellow]")
        time.sleep(1.5)
        return

    # ===== Menu =====
    for i, f in enumerate(folders, 1):
        console.print(f"[cyan]{i}[/cyan] {f.name}")

    delete_all_idx = len(folders) + 1
    back_idx = len(folders) + 2

    console.print(f"[red]{delete_all_idx}[/red] Delete ALL (FAST)")
    console.print(f"[yellow]{back_idx}[/yellow] Back")

    try:
        choice = int(Prompt.ask("Select option"))

        if choice == back_idx:
            return

        # ===== SAFETY FUNCTION =====
        def safe_rm(path: Path):
            # 🚨 CRITICAL SAFETY CHECKS
            path = path.resolve()

            if not str(path).startswith(str(unpacked_dir.resolve())):
                raise Exception("Unsafe path detected!")

            if path == Path("/") or str(path) in ("", ".", "/data", "/sdcard"):
                raise Exception("Refusing dangerous delete!")

            # ⚡ Ultra-fast delete
            subprocess.run(
                ["rm", "-rf", "--", str(path)],
                check=True
            )

        # ===== Delete ALL =====
        if choice == delete_all_idx:
            confirm = Prompt.ask(
                f"[red]Delete ALL unpacked data for {type_name}? (y/n)[/red]",
                choices=['y', 'n']
            )

            if confirm != 'y':
                console.print("[yellow]⚠ Cancelled[/yellow]")
                return

            try:
                safe_rm(unpacked_dir)
                unpacked_dir.mkdir(parents=True, exist_ok=True)  # recreate

                console.print(f"[green]🔥 Deletion Completed![/green]")

            except Exception as e:
                console.print(f"[red]❌ Failed: {e}[/red]")

        # ===== Delete SINGLE =====
        elif 1 <= choice <= len(folders):
            folder = folders[choice - 1]

            confirm = Prompt.ask(
                f"[red]Delete {folder.name}? (y/n)[/red]",
                choices=['y', 'n']
            )

            if confirm != 'y':
                return

            try:
                safe_rm(folder)
                console.print(f"[green]🔥 Deleted instantly: {folder.name}[/green]")

            except Exception as e:
                console.print(f"[red]❌ Failed: {e}[/red]")

        else:
            console.print("[red]❌ Invalid selection[/red]")

    except ValueError:
        console.print("[red]❌ Invalid input[/red]")

    Prompt.ask("Press Enter to continue...")
        
#=================== SEARCH TEXT IN FILE ==================

def search_text_in_files(folder_type: str, type_name: str):
    '''Search for text content in unpacked files.'''
    unpacked_dir = BASE_DIR / folder_type / 'UNPACKED'

    # ❌ FIXED: condition was inverted
    if not unpacked_dir.exists() or not any(unpacked_dir.iterdir()):
        console.print(Panel(f'''[red]❌ No unpacked data found for {type_name}![/red]\n[cyan]💡 Please unpack files first to use search functionality.[/cyan]''', title='Error', border_style='red'))
        time.sleep(1.9)
        return None

    folders = [d for d in unpacked_dir.iterdir() if d.is_dir()]

    # ❌ FIXED: condition was inverted
    if not folders:
        console.print(Panel(f'''[red]❌ No unpacked folders found for {type_name}![/red]''', title='Error', border_style='red'))
        time.sleep(1.9)
        return None

    table = Table(title=f'''Select Unpacked Folder - {type_name}''', box=box.SIMPLE, style='cyan')
    table.add_column('No.', style='cyan', justify='center')
    table.add_column('Folder Name', style='white')
    table.add_column('Files Count', style='yellow')

    for i, folder in enumerate(folders, 1):
        file_count = len(list(folder.rglob('*')))
        table.add_row(str(i), folder.name, str(file_count))

    console.print(table)

    try:
        choice = int(Prompt.ask(f'''[white]Select folder to search in (1-{len(folders)})[/white]''', console=console))

        # ❌ FIXED: wrong condition (__CHAOS... removed)
        if not (1 <= choice <= len(folders)):
            console.print(Panel('[red]❌ Invalid selection[/red]', title='Error', border_style='red'))
            time.sleep(1.9)
            return None

        selected_folder = folders[choice - 1]

        search_text = Prompt.ask('[white]Enter text to search[/white]', console=console).strip()

        # ❌ FIXED: condition inverted
        if not search_text:
            console.print(Panel('[red]❌ Search text cannot be empty[/red]', title='Error', border_style='red'))
            time.sleep(1.1)
            return None

        console.print(Panel(f'''[blue]🔍 Searching for: '{search_text}' in {selected_folder.name}[/blue]''', title='Searching', border_style='blue'))

        search_results_dir = BASE_DIR / folder_type / 'SEARCH_TEXT' / f'''text_search_{search_text[:20]}'''
        search_results_dir.mkdir(parents=True, exist_ok=True)

        found_files = []

        with Progress(
            SpinnerColumn(),
            TextColumn('[progress.description]{task.description}'),
            BarColumn(),
            TextColumn('[progress.percentage]{task.percentage:>3.0f}%'),
            TimeElapsedColumn(),
            console=console,
            expand=True
        ) as progress:

            file_list = [f for f in selected_folder.rglob('*') if f.is_file()]
            total_files = len(file_list)

            task_id = progress.add_task('[cyan]Searching files...', total=total_files)

            for file_path in file_list:
                progress.update(task_id, description=f'''[cyan]Searching: {file_path.name[:30]}...''')

                try:
                    with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                        content = f.read()
                        if search_text.lower() in content.lower():
                            found_files.append(file_path)

                            relative_path = file_path.relative_to(selected_folder)
                            dest_path = search_results_dir / relative_path
                            dest_path.parent.mkdir(parents=True, exist_ok=True)
                            shutil.copy2(file_path, dest_path)

                except:
                    try:
                        with open(file_path, 'rb') as f:
                            content = f.read()
                            if search_text.encode('utf-8', errors='ignore') in content:
                                found_files.append(file_path)

                                relative_path = file_path.relative_to(selected_folder)
                                dest_path = search_results_dir / relative_path
                                dest_path.parent.mkdir(parents=True, exist_ok=True)
                                shutil.copy2(file_path, dest_path)
                    except:
                        pass

                # ❌ FIXED: removed infinite loop (__CHAOS_PY_TEST_NOT_INIT_ERR__)
                progress.update(task_id, advance=1)

        # ✅ FINAL RESULT (was wrongly indented inside loop)
        console.print(Panel(f'''[green]✅ Search complete![/green]
[cyan]📁 Searched in: {selected_folder.name}[/cyan]
[cyan]🔍 Search text: '{search_text}'[/cyan]
[cyan]📄 Files searched: {total_files}[/cyan]
[cyan]✅ Files found: {len(found_files)}[/cyan]
[cyan]📂 Results saved to: {search_results_dir}[/cyan]''', title='Search Results', border_style='green'))

        if found_files:
            table = Table(title='Found Files', box=box.SIMPLE, style='green')
            table.add_column('No.', style='green', justify='center')
            table.add_column('File Name', style='white')
            table.add_column('Path', style='yellow')

            for i, file_path in enumerate(found_files[:20], 1):
                relative_path = file_path.relative_to(selected_folder)
                table.add_row(str(i), file_path.name, str(relative_path))

            if len(found_files) > 20:
                table.add_row('...', f'''... and {len(found_files)-20} more files''', '...')

            console.print(table)

        Prompt.ask('[white]Press Enter to continue...[/white]', console=console, default='')
        return None

    except ValueError:
        console.print(Panel('[red]❌ Invalid input[/red]', title='Error', border_style='red'))
    except Exception as e:
        console.print(Panel(f'''[red]❌ Search failed: {e}[/red]''', title='Error', border_style='red'))
        traceback.print_exc()
#=================== SEARCH FILE BY NAME ==================
def search_files_by_name(folder_type: str, type_name: str):
    '''Search for files by name in unpacked folders.'''
    unpacked_dir = BASE_DIR / folder_type / 'UNPACKED'

    # ❌ FIXED
    if not unpacked_dir.exists() or not any(unpacked_dir.iterdir()):
        console.print(Panel(f'''[red]❌ No unpacked data found for {type_name}![/red]\n[cyan]💡 Please unpack files first to use search functionality.[/cyan]''', title='Error', border_style='red'))
        Prompt.ask('[white]Press Enter to continue...[/white]', console=console, default='')
        return None

    folders = [d for d in unpacked_dir.iterdir() if d.is_dir()]

    # ❌ FIXED
    if not folders:
        console.print(Panel(f'''[red]❌ No unpacked folders found for {type_name}![/red]''', title='Error', border_style='red'))
        Prompt.ask('[white]Press Enter to continue...[/white]', console=console, default='')
        return None

    table = Table(title=f'''Select Unpacked Folder - {type_name}''', box=box.SIMPLE, style='cyan')
    table.add_column('No.', style='cyan', justify='center')
    table.add_column('Folder Name', style='white')
    table.add_column('Files Count', style='yellow')

    for i, folder in enumerate(folders, 1):
        file_count = len(list(folder.rglob('*')))
        table.add_row(str(i), folder.name, str(file_count))

    console.print(table)

    try:
        choice = int(Prompt.ask(f'''[white]Select folder to search in (1-{len(folders)})[/white]''', console=console))

        # ❌ FIXED
        if not (1 <= choice <= len(folders)):
            console.print(Panel('[red]❌ Invalid selection[/red]', title='Error', border_style='red'))
            return None

        selected_folder = folders[choice - 1]

        search_filename = Prompt.ask('[white]Enter filename to search (supports * wildcards)[/white]', console=console).strip()

        # ❌ FIXED
        if not search_filename:
            console.print(Panel('[red]❌ Filename cannot be empty[/red]', title='Error', border_style='red'))
            return None

        console.print(Panel(f'''[blue]🔍 Searching for: '{search_filename}' in {selected_folder.name}[/blue]''', title='Searching', border_style='blue'))

        search_results_dir = BASE_DIR / folder_type / 'SMART_SEARCH' / f'''name_search_{search_filename[:20].replace('*','wildcard')}'''
        search_results_dir.mkdir(parents=True, exist_ok=True)

        found_files = []

        # ⚡ Optimized regex (safe wildcard handling)
        pattern = re.escape(search_filename).replace(r'\*', '.*')
        regex = re.compile(pattern, re.IGNORECASE)

        file_list = [f for f in selected_folder.rglob('*') if f.is_file()]
        total_files = len(file_list)

        with Progress(
            SpinnerColumn(),
            TextColumn('[progress.description]{task.description}'),
            BarColumn(),
            TextColumn('[progress.percentage]{task.percentage:>3.0f}%'),
            TimeElapsedColumn(),
            console=console,
            expand=True
        ) as progress:

            task_id = progress.add_task('[cyan]Searching files...', total=total_files)

            for file_path in file_list:
                progress.update(task_id, description=f'''[cyan]Searching: {file_path.name[:30]}...''')

                if regex.search(file_path.name):
                    found_files.append(file_path)

                    relative_path = file_path.relative_to(selected_folder)
                    dest_path = search_results_dir / relative_path
                    dest_path.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(file_path, dest_path)

                progress.update(task_id, advance=1)

        console.print(Panel(f'''[green]✅ Search complete![/green]
[cyan]📁 Searched in: {selected_folder.name}[/cyan]
[cyan]🔍 Search pattern: '{search_filename}'[/cyan]
[cyan]📄 Files searched: {total_files}[/cyan]
[cyan]✅ Files found: {len(found_files)}[/cyan]
[cyan]📂 Results saved to: {search_results_dir}[/cyan]''', title='Search Results', border_style='green'))

        if found_files:
            table = Table(title='Found Files', box=box.SIMPLE, style='green')
            table.add_column('No.', style='green', justify='center')
            table.add_column('File Name', style='white')
            table.add_column('Path', style='yellow')
            table.add_column('Size', style='cyan')

            for i, file_path in enumerate(found_files[:20], 1):
                relative_path = file_path.relative_to(selected_folder)
                size = file_path.stat().st_size
                size_str = f'''{size/1024:.1f} KB''' if size < 1048576 else f'''{size/1048576:.1f} MB'''
                table.add_row(str(i), file_path.name, str(relative_path), size_str)

            if len(found_files) > 20:
                table.add_row('...', f'''... and {len(found_files)-20} more files''', '...', '...')

            console.print(table)
        else:
            console.print(Panel(f'''[yellow]⚠ No files found matching pattern: '{search_filename}'[/yellow]''', title='No Results', border_style='yellow'))

        Prompt.ask('[white]Press Enter to continue...[/white]', console=console, default='')
        return None

    except ValueError:
        console.print(Panel('[red]❌ Invalid input[/red]', title='Error', border_style='red'))
    except Exception as e:
        console.print(Panel(f'''[red]❌ Search failed: {e}[/red]''', title='Error', border_style='red'))
        traceback.print_exc()

#=================== FILE DUMP FUNCTION ==================

import mmap
import hashlib
from pathlib import Path
def quick_block_fingerprint(pak_path: Path, entry):
  '''
Fast fingerprint using first 1KB of each compressed block
No decrypt, no decompress
'''
  h = hashlib.md5()

  # Safety: handle empty blocks
  if not entry.compressed_blocks:
    return h.digest()

  indices = PakCrypto.generate_block_indices(
    len(entry.compressed_blocks),
    entry.encryption_method
  )

  with open(pak_path, 'rb') as f:
    for real_idx in indices:
      if real_idx >= len(entry.compressed_blocks):
        continue

      block = entry.compressed_blocks[real_idx]

      start = block.start
      end = block.end
      size = end - start

      # Safety: skip invalid blocks
      if size <= 0:
        continue

      try:
        f.seek(start)
        data = f.read(min(1024, size))

        if data:
          h.update(data)

      except Exception:
        continue

  return h.digest()

def _load_pak_original(pak_path: Path):
  class _SafePak(TencentPakFile):
    def _verify_stem_hash(self):
      super()._verify_stem_hash()

    def _verify_index_hash(self, index_data):
      super()._verify_index_hash(index_data)

  try:
    return _SafePak(pak_path)
  except Exception as e:
    raise RuntimeError(f'''{pak_path.name} load failed: {type(e).__name__}: {e}''') from e


def _load_pak_modded_raw(pak_path: Path, pak_org):
  class _RawPak(TencentPakFile):
    def _verify_stem_hash(self):
      return None

    def _verify_index_hash(self, index_data):
      return None

    def _tencent_load_index(self):
      return None

  try:
    pak_mod = _RawPak(pak_path)
  except Exception as e:
    raise RuntimeError(f'''{pak_path.name} load failed: {type(e).__name__}: {e}''') from e

  # Safety: ensure original has required attributes
  if not hasattr(pak_org, '_index') or not pak_org._index:
    raise RuntimeError('Original PAK index missing or invalid')

  # FIX: avoid shared reference (shallow copy is enough here)
  pak_mod._index = dict(pak_org._index)

  # Copy metadata safely
  pak_mod._pak_info = getattr(pak_org, '_pak_info', None)
  pak_mod._mount_point = getattr(pak_org, '_mount_point', None)
  pak_mod._zstd_dict = getattr(pak_org, '_zstd_dict', None)

  return pak_mod

def _pick_pak_simple(paks: list, title: str):
  console.print(Panel(f'''[cyan]{title}[/cyan]''', border_style='cyan'))

  # Safety: handle empty list
  if not paks:
    console.print('[red]❌ No PAK files found![/red]')
    time.sleep(0.30)
    return None

  for i, p in enumerate(paks, 1):
    console.print(f'''  [yellow]{i}[/yellow] ➡ {p.name}''')

  try:
    choice = int(Prompt.ask('Select number', default='1')) - 1

    # Safety: bounds check
    if 0 <= choice < len(paks):
      return paks[choice]

  except Exception:
    pass

  return None


def _get_original_paks(folder_type: str):
  primary = BASE_DIR / folder_type / 'COMPARE_DAT' / 'Original_PAK'
  fallback = BASE_DIR / folder_type / 'INPUT'

  primary.mkdir(parents=True, exist_ok=True)
  fallback.mkdir(parents=True, exist_ok=True)

  paks = list(primary.glob('*.pak'))

  if paks:
    return (paks, 'COMPARE_DAT/Original_PAK')
  else:
    fallback_paks = list(fallback.glob('*.pak'))
    return (fallback_paks, 'INPUT (fallback)')

def compare_dat_menu(folder_type: str):
    MENU_COLOR = '#66ff99'
    DESC_COLOR = '#ffcc66'
    TITLE_COLOR = '#57ffc7'

    while True:
        clear_screen()
        show_banner()
        console.print(Panel(
            f'[bold {TITLE_COLOR}]COMPARE & DUMP PAK[/bold {TITLE_COLOR}]\n'
            f'[{TITLE_COLOR}]' + '────────────────────────────' + f'[/]\n\n'
            f'[bold {MENU_COLOR}][1][/bold {MENU_COLOR}] NORMAL DUMP         '
            f'[bold {DESC_COLOR}]➛ Fast Metadata + Fingerprint[/bold {DESC_COLOR}]\n'
            f'[bold {MENU_COLOR}][2][/bold {MENU_COLOR}] DECRYPT + DUMP      '
            f'[bold {DESC_COLOR}]➛ Decrypt & Dump Encrypted Pak [/bold {DESC_COLOR}]\n\n'
            f'[bold red][0][/bold red] BACK',
            border_style='cyan',
            padding=(1, 3)
        ))
        choice = Prompt.ask('[bold yellow]Select option[/bold yellow]', choices=['1', '2', '0'], default='0')

        if choice == '0':
            return None
        else:
            compare_dir = BASE_DIR / folder_type / 'COMPARE_DAT'
            modded_dir = compare_dir / 'Modded_PAK'
            output_dir = compare_dir / 'Modified_Files'

            modded_dir.mkdir(parents=True, exist_ok=True)
            output_dir.mkdir(parents=True, exist_ok=True)

            orig_paks, src_label = _get_original_paks(folder_type)
            mod_paks = list(modded_dir.glob('*.pak'))

            if not orig_paks:
                console.print(Panel(
                    '[red]❌ Original PAK Not Found!\n[/red][white]Rakho: COMPARE_DAT/Original_PAK  ya  INPUT[/white]',
                    border_style='red'
                ))
                time.sleep(1.9)
                continue

            if not mod_paks:
                console.print(Panel(
                    f'[red]❌ Modded PAK Not Found!\n[/red][white]Rakho: {modded_dir}[/white]',
                    border_style='red'
                ))
                time.sleep(1.9)
                continue

            console.print(f'\n[cyan]Original source: {src_label}[/cyan]')

            orig_pak = _pick_pak_simple(orig_paks, 'Select ORIGINAL PAK')
            if not orig_pak:
                continue

            mod_pak = _pick_pak_simple(mod_paks, 'Select MODDED PAK')
            if not mod_pak:
                continue

            if choice == '1':
                console.print(Panel(
                    '[bold cyan]⚡ NORMAL COMPARE & EXTRACT[/bold cyan]\n'
                    '[white]Metadata + Fingerprint • Fully Decrypted Output[/white]',
                    border_style='cyan'
                ))

                console.print(Panel(
                    '[cyan]Extraction Mode[/cyan]\n\n'
                    '[green]1️⃣  Full File Unpack (Decrypted)[/green]\n'
                    '[cyan]2️⃣  Chunk Unpack (Block-wise)[/cyan]',
                    border_style='cyan'
                ))

                mode = Prompt.ask('Choose mode', choices=['1', '2'], default='1')

                console.print('\n[yellow]🔄 Loading PAK indexes...[/yellow]')
                try:
                    orig = _load_pak_original(orig_pak)
                    mod = _load_pak_modded_raw(mod_pak, orig)
                except Exception as e:
                    console.print(Panel(f'[red]❌ {e}[/red]', border_style='red'))
                    time.sleep(0.30)
                    continue

                modified = []
                console.print('\n[yellow]⚡ Comparing files...[/yellow]')

                for dir_path, orig_files in orig._index.items():
                    mod_files = mod._index.get(dir_path)
                    if not mod_files:
                        continue

                    for name, o_entry in orig_files.items():
                        m_entry = mod_files.get(name)
                        if not m_entry:
                            continue

                        same = (
                            o_entry.uncompressed_size == m_entry.uncompressed_size and
                            len(o_entry.compressed_blocks) == len(m_entry.compressed_blocks)
                        )

                        if same:
                            for ob, mb in zip(o_entry.compressed_blocks, m_entry.compressed_blocks):
                                if (ob.end - ob.start) != (mb.end - mb.start):
                                    same = False
                                    break

                        if same:
                            try:
                                if quick_block_fingerprint(orig_pak, o_entry) != quick_block_fingerprint(mod_pak, m_entry):
                                    same = False
                            except Exception:
                                same = False

                        if not same:
                            modified.append((dir_path, name, m_entry))

                if not modified:
                    console.print('[green]✅ No modified files found[/green]')
                    time.sleep(1.2)
                    continue

                console.print(Panel(
                    f'[bold green]✅ Modified Files Found: {len(modified)}[/]\n'
                    '[cyan]Starting extraction...[/cyan]',
                    border_style='green'
                ))

                extracted = 0
                for dir_path, name, entry in modified:
                    indices = PakCrypto.generate_block_indices(
                        len(entry.compressed_blocks),
                        entry.encryption_method
                    )

                    try:
                        if mode == '1':
                            full_data = bytearray()

                            with open(mod_pak, 'rb') as f:
                                for real_idx in indices:
                                    block = entry.compressed_blocks[real_idx]

                                    f.seek(block.start)
                                    raw_size = block.end - block.start

                                    read_size = (
                                        PakCrypto.align_encrypted_content_size(raw_size, entry.encryption_method)
                                        if entry.encrypted else raw_size
                                    )

                                    raw = f.read(read_size)

                                    if entry.encrypted:
                                        raw = PakCrypto.decrypt_block(raw, Path(name), entry.encryption_method)

                                    if entry.compression_method != CM_NONE:
                                        try:
                                            raw = PakCompression.decompress_block(raw, mod._zstd_dict, entry.compression_method)
                                        except Exception:
                                            pass

                                    full_data.extend(raw)

                            out_path = output_dir / dir_path / name
                            out_path.parent.mkdir(parents=True, exist_ok=True)
                            out_path.write_bytes(full_data)

                            console.print(f'[green]✔ Extracted:[/] {name}')

                        else:
                            base = Path(name).stem
                            ext = Path(name).suffix

                            chunk_dir = output_dir / 'SINGLE_UNPACK' / base
                            chunk_dir.mkdir(parents=True, exist_ok=True)

                            with open(mod_pak, 'rb') as f:
                                for i, real_idx in enumerate(indices):
                                    block = entry.compressed_blocks[real_idx]

                                    f.seek(block.start)
                                    raw_size = block.end - block.start

                                    read_size = (
                                        PakCrypto.align_encrypted_content_size(raw_size, entry.encryption_method)
                                        if entry.encrypted else raw_size
                                    )

                                    data = f.read(read_size)

                                    if entry.encrypted:
                                        data = PakCrypto.decrypt_block(data, Path(name), entry.encryption_method)

                                    if entry.compression_method != CM_NONE:
                                        data = PakCompression.decompress_block(data, mod._zstd_dict, entry.compression_method)

                                    (chunk_dir / f'{base}_{i}{ext}').write_bytes(data)

                            console.print(f'[cyan]✔ Chunk Extracted:[/] {name}')

                    except Exception as ex:
                        console.print(f'[red]✖ Failed {name}: {ex}[/red]')

                    extracted += 1

                console.print(Panel(
                    f'[bold green]🎉 EXTRACTION COMPLETE[/bold green]\n'
                    f'[cyan]Files Extracted:[/] {extracted}',
                    border_style='green'
                ))
                Prompt.ask('[white]Press Enter to continue...[/white]', default='')

            elif choice == '2':
                console.print(Panel(
                    '[bold cyan]🔬 DECRYPT + COMPARE[/bold cyan]\n'
                    '[white]Decrypt & Dump Modified Dats[/white]',
                    border_style='cyan'
                ))

                console.print('\n[yellow]🔄 Loading PAK files into memory...[/yellow]')

                try:
                    pak_org = _load_pak_original(orig_pak)
                except Exception as e:
                    console.print(Panel(f'[red]❌ Original PAK load failed!\n{e}[/red]', border_style='red'))
                    time.sleep(1.5)
                    continue

                if not pak_org._index:
                    console.print(Panel(
                        '[red]❌ Original PAK index empty!\n'
                        '[white]PAK decrypt nahi hua — keys check karo.[/white][/red]',
                        border_style='red'
                    ))
                    time.sleep(1.9)
                    continue

                try:
                    pak_mod = _load_pak_modded_raw(mod_pak, pak_org)
                except Exception as e:
                    console.print(Panel(f'[red]❌ Modded PAK load failed!\n{e}[/red]', border_style='red'))
                    time.sleep(1.9)
                    continue

                console.print('[bold yellow]🔧 Original index injected into Modded PAK[/bold yellow]')

                # -----------------------------
                # 🔧 Helpers
                # -----------------------------
                def _extract_entry(pak_path, entry, pak_obj):
                    result = bytearray()

                    indices = PakCrypto.generate_block_indices(
                        len(entry.compressed_blocks),
                        entry.encryption_method
                    )

                    with open(pak_path, 'rb') as f:
                        for real_idx in indices:
                            block = entry.compressed_blocks[real_idx]

                            f.seek(block.start)
                            raw_size = block.end - block.start

                            read_size = (
                                PakCrypto.align_encrypted_content_size(raw_size, entry.encryption_method)
                                if entry.encrypted else raw_size
                            )

                            data = f.read(read_size)

                            # 🔐 Decrypt
                            if entry.encrypted:
                                data = PakCrypto.decrypt_block(
                                    data,
                                    Path(entry.filename),
                                    entry.encryption_method
                                )

                            # 📦 Decompress
                            if entry.compression_method != CM_NONE:
                                try:
                                    data = PakCompression.decompress_block(
                                        data,
                                        pak_obj._zstd_dict,
                                        entry.compression_method
                                    )
                                except Exception:
                                    pass

                            result.extend(data)

                    return bytes(result)

                def _flatten(pak_obj):
                    flat = {}
                    for dir_path, files in pak_obj._index.items():
                        for name, entry in files.items():
                            if entry:
                                entry.filename = name  # 🔥 IMPORTANT FIX
                                full_path = str(dir_path / name).replace('\\', '/')
                                flat[full_path] = (dir_path, name, entry)
                    return flat

                flat_org = _flatten(pak_org)
                flat_mod = _flatten(pak_mod)

                console.print(f'\n[cyan]Scanning {len(flat_mod)} files for .uasset / .uexp changes...[/cyan]\n')

                extracted_count = 0
                failed_count = 0

                with Progress(
                    SpinnerColumn(),
                    TextColumn('[progress.description]{task.description}'),
                    BarColumn(),
                    TextColumn('[progress.percentage]{task.percentage:>3.0f}%'),
                    TimeElapsedColumn(),
                    console=console
                ) as progress:

                    task = progress.add_task('[cyan]Scanning & Extracting...', total=len(flat_mod))

                    for f_path, (dir_path, name, mod_entry) in flat_mod.items():
                        try:
                            if f_path.lower().endswith(('.uasset', '.uexp')):
                                is_modified = False

                                if f_path in flat_org:
                                    _, _, org_entry = flat_org[f_path]

                                    # ✅ FIXED SIZE CHECK
                                    if mod_entry.uncompressed_size != org_entry.uncompressed_size:
                                        is_modified = True
                                    else:
                                        try:
                                            # ⚡ FAST MEMORY COMPARE
                                            org_data = pak_org._peek_content(
                                                org_entry.offset,
                                                org_entry.size,
                                                org_entry.encryption_method
                                            )
                                            mod_data = pak_mod._peek_content(
                                                mod_entry.offset,
                                                mod_entry.size,
                                                mod_entry.encryption_method
                                            )

                                            if bytes(org_data) != bytes(mod_data):
                                                is_modified = True

                                        except Exception:
                                            failed_count += 1

                                else:
                                    is_modified = True  # new file

                                # 🚀 LIVE EXTRACTION UI
                                if is_modified:
                                    try:
                                        enc_str = pak_mod._get_method_str(mod_entry.encryption_method, True)
                                        comp_str = pak_mod._get_method_str(mod_entry.compression_method, False)

                                        console.print(f'''[bold cyan]→ Extracting file[/] [white]{name}[/] [cyan][{comp_str}/{enc_str}][/]''')

                                        out_path = output_dir / dir_path / name
                                        out_path.parent.mkdir(parents=True, exist_ok=True)

                                        # ✅ REAL EXTRACTION (FIXED)
                                        data = _extract_entry(mod_pak, mod_entry, pak_mod)

                                        with open(out_path, 'wb') as f:
                                            f.write(data)

                                        console.print(f"[green]✔ Extracted: {name}[/green]")

                                        extracted_count += 1

                                    except Exception as e:
                                        console.print(f"[red]✖ Failed: {name} ({e})[/red]")
                                        failed_count += 1

                        finally:
                            progress.advance(task)

                console.print(Panel(
                    f'[bold green]🎉 DECRYPT + COMPARE COMPLETE[/bold green]\n'
                    f'[cyan]Modified Files Extracted:[/] {extracted_count}\n'
                    f'[red]Failed:[/] {failed_count}\n'
                    f'[yellow]Output:[/]\n{output_dir}',
                    border_style='green'
                ))

                Prompt.ask('[white]Press Enter to continue...[/white]', default='')

#=================== AUTO FPS FUNCTION ==================

from pathlib import Path
import shutil

# =========================
# 📁 BASE CONFIG
# =========================
FPS_ROOT = lambda: BASE_DIR / '120 FPS'
FPS_BGMI_DIR = lambda: FPS_ROOT() / 'BGMI'
FPS_PUBG_DIR = lambda: FPS_ROOT() / 'PUBG'

FPS_SUB_DIRS = ['INPUT PAK', 'OUTPUT PAK', 'EDITED DAT']
FPS_TARGET_FILE = 'Client120FPSMapping.uexp'

KNOWN_120FPS_MODELS = [
    'Infinix X6873','Infinix X6871','XT2507-2','CPH2613','CPH2661','V2241HA',
    'RMX5061','NX712J','XT2301-5','M381Q','PGT-AN20','NX733J','23046RP50C',
    'PJJ110','24069PC21G','NP03J','NX769J','V2332A','A024','OPD2415','PGFM10',
    'V2337A','V2359A','V2366GA','V2217A','PJD110','PKC110','PJE110','25010PN30G',
    '24129PN74G','A065','SM-S926B','A001','A059','V2243A','RMX5032','ASUS_AI2205_C',
    'MEIZU 20','V2232A','25010PN30C','I2405','PKX110','PLM110','PLE110','24069PC21I',
    'SM-S721B','RMX5085','SM-S937B','motorola edge 60 pro','RMX5030','RMX5210',
    'RMX3851','PLG110'
]

# =========================
# 📁 DIR SETUP
# =========================
def _fps_ensure_dirs():
    for game_dir in (FPS_BGMI_DIR(), FPS_PUBG_DIR()):
        for sub in FPS_SUB_DIRS:
            (game_dir / sub).mkdir(parents=True, exist_ok=True)

# =========================
# ⚡ PATCH ENGINE
# =========================
def _fps_patch_model(data: bytearray, user_model: str) -> bool:
    new_bytes = user_model.encode('utf-8')
    patched = False

    for target in KNOWN_120FPS_MODELS:
        old_bytes = target.encode('utf-8')

        if old_bytes not in data:
            continue

        if len(new_bytes) > len(old_bytes):
            continue

        idx = 0
        while True:
            pos = data.find(old_bytes, idx)
            if pos == -1:
                break

            ahead = data[pos:pos + 80]

            if b'120' in ahead and b'90' not in ahead:
                data[pos:pos + len(old_bytes)] = new_bytes.ljust(len(old_bytes), b'\x00')
                patched = True

            idx = pos + 1

    return patched

# =========================
# 🚀 MAIN RUNNER (SAFE + FIXED)
# =========================
def _fps_run(game_label: str, game_dir: Path, user_model: str):
    try:
        input_dir = game_dir / 'INPUT PAK'
        output_dir = game_dir / 'OUTPUT PAK'
        edited_dir = game_dir / 'EDITED DAT'

        pak_files = sorted(input_dir.glob('*.pak'))

        if not pak_files:
            console.print(Panel(f"[red]❌ No .pak found[/red]\n{input_dir}", border_style='red'))
            time.sleep(0.30)
            return

        pak_file = pak_files[0] if len(pak_files) == 1 else _fps_select_pak(pak_files)

        console.print(f"\n[dim]PAK: {pak_file.name}[/dim]")
        console.print('[cyan]━━━ STEP 1/3 : UNPACKING ━━━[/cyan]')

        pak_inst = TencentPakFile(pak_file, is_od=False)

        found_entry = None
        found_dir = None

        for dir_path, files in pak_inst._index.items():
            if FPS_TARGET_FILE in files:
                found_entry = files[FPS_TARGET_FILE]
                found_dir = dir_path
                break

        if not found_entry:
            console.print("[red]❌ Target file not found in PAK[/red]")
            time.sleep(1.2)
            return

        mount_point = pak_inst._mount_point
        edited_file = edited_dir / mount_point / found_dir / FPS_TARGET_FILE

        # FIX: always create full path (CRASH FIX)
        edited_file.parent.mkdir(parents=True, exist_ok=True)

        pak_inst._write_to_disk(edited_file, found_entry)
        console.print("[green]✔ Extracted[/green]")

        # ================= PATCH =================
        console.print('[cyan]━━━ STEP 2/3 : PATCHING ━━━[/cyan]')

        data = bytearray(edited_file.read_bytes())

        if not _fps_patch_model(data, user_model):
            console.print("[red]❌ No compatible model found[/red]")
            time.sleep(0.30)
            return

        edited_file.write_bytes(data)
        console.print(f"[green]✔ Model patched → {user_model}[/green]")

        # ================= REPACK =================
        console.print('[cyan]━━━ STEP 3/3 : REPACKING ━━━[/cyan]')

        output_dir.mkdir(parents=True, exist_ok=True)
        output_pak = output_dir / pak_file.name

        shutil.copy2(pak_file, output_pak)

        pak_inst.repack(edited_dir, output_pak)

        console.print("[green]✔ Repacked[/green]")

        console.print(Panel(
            f"[bold green]🎉 {game_label} 120 FPS DONE![/bold green]\nModel: {user_model}",
            border_style='green'
        ))

    except Exception as e:
        console.print(f"[red]❌ Error: {e}[/red]")

    finally:
        Prompt.ask("\nPress Enter to return to menu", default='')

# =========================
# 📦 SELECTOR (UNCHANGED)
# =========================
def _fps_select_pak(pak_files):
    for i, f in enumerate(pak_files, 1):
        console.print(f"[cyan]{i}[/cyan] {f.name}")

    try:
        idx = int(Prompt.ask("Select PAK", default='1')) - 1
        if 0 <= idx < len(pak_files):
            return pak_files[idx]
    except:
        pass

    return pak_files[0]

# =========================
# 🎮 UI HANDLER (UNCHANGED)
# =========================
def handle_auto_120fps():
    _fps_ensure_dirs()

    while True:
        clear_screen()
        show_banner()

        bgmi_ok = any((FPS_BGMI_DIR() / 'INPUT PAK').glob('*.pak'))
        pubg_ok = any((FPS_PUBG_DIR() / 'INPUT PAK').glob('*.pak'))

        def tick(x): return "[green]✔[/green]" if x else "[red]✗[/red]"

        console.print(f"""
[1] BGMI {tick(bgmi_ok)}
[2] PUBG {tick(pubg_ok)}
[0] Back
""")

        choice = Prompt.ask("Select", default='0')

        if choice == '0':
            return

        if choice == '1':
            game_label = 'BGMI'
            game_dir = FPS_BGMI_DIR()
        elif choice == '2':
            game_label = 'PUBG'
            game_dir = FPS_PUBG_DIR()
        else:
            console.print("[red]❌ Invalid selection[/red]")
            time.sleep(0.20)
            continue

        user_model = Prompt.ask(f"Enter {game_label} model").strip()

        if not user_model:
            console.print("[red]❌ Empty model[/red]")
            time.sleep(0.20)
            continue

        _fps_run(game_label, game_dir, user_model)

#============= SM4 FINDER ================
import os
import sys
import re
import shutil
import time                         # ← added for final sleep
from datetime import datetime
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor, as_completed
import pyfiglet

from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.prompt import Prompt
from rich import box
from rich.progress import Progress, SpinnerColumn, BarColumn, TextColumn, TimeElapsedColumn
from rich.text import Text
from rich.align import Align

# Optional color support
try:
    from colorama import Fore, Style
    COLORAMA_AVAILABLE = True
except:
    COLORAMA_AVAILABLE = False

console = Console()

# 🔥 SELF FILE
PAIN_FILE = Path(sys.argv[0]).resolve()


# ---------------- COMPARISON (FINAL MERGED) ---------------- #
from rich.bar import Bar
from rich.style import Style

class GradientBar(BarColumn):
    """Progress bar that changes its complete colour based on the percentage."""

    def _hex_to_rgb(self, hex_color):
        hex_color = hex_color.lstrip("#")
        return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))

    def _rgb_to_hex(self, rgb):
        return "#{:02x}{:02x}{:02x}".format(*rgb)

    def _interpolate(self, c1, c2, t):
        return tuple(int(a + (b - a) * t) for a, b in zip(c1, c2))

    def _get_gradient_color(self, percent):
        # 🎨 gradient stops
        stops = [
            (0.0,  "#ffff00"),  # yellow
            (0.25, "#a020f0"),  # purple
            (0.45, "#0080ff"),  # blue
            (1.0,  "#00ff88"),  # green
        ]

        for i in range(len(stops) - 1):
            p1, c1 = stops[i]
            p2, c2 = stops[i + 1]

            if p1 <= percent <= p2:
                t = (percent - p1) / (p2 - p1)
                rgb = self._interpolate(
                    self._hex_to_rgb(c1),
                    self._hex_to_rgb(c2),
                    t
                )
                return self._rgb_to_hex(rgb)

        return stops[-1][1]

    def render(self, task):
        total = task.total or 1
        percent = task.completed / total

        color = self._get_gradient_color(percent)

        self.complete_style = color
        self.finished_style = color

        return super().render(task)


# ---------------- COMPARISON HELPERS ---------------- #

def compare_keys(existing_keys, new_keys):
    existing_set = set(existing_keys)
    new_set = set(new_keys)

    present = sorted(existing_set & new_set)
    missing = sorted(new_set - existing_set)

    return present, missing


def show_comparison(title, existing_keys, new_keys):
    present, missing = compare_keys(existing_keys, new_keys)

    MC = '#66ff99'
    DC = '#ffcc66'
    TC = '#00bfff'

    # ---------------- PANEL SUMMARY ---------------- #
    lines = []
    lines.append(f"[bold {MC}]Script mein exist:[/] {len(existing_keys)} keys")
    lines.append(f"[bold {DC}]New scan keys:[/] {len(new_keys)} keys")
    lines.append(f"[dim]{'─' * 28}[/]")

    for k in present:
        lines.append(f"[green]✔ {k}  → Script mein hai[/green]")

    for k in missing:
        lines.append(f"[red]✖ {k}  → Script mein nahi hai[/red]")

    console.print(Panel(
        "\n".join(lines),
        title=f"[bold {TC}]{title} COMPARE[/]",
        border_style="cyan",
        padding=(1, 3)
    ))

    return present, missing


# ---------------- UTIL ---------------- #
def clear_screen():
    if os.name == 'nt':
        os.system('cls')
    else:
        os.system('clear')


# ---------------- DIFF PANEL UI ---------------- #

def show_diff_panel(title, removed, added):
    TC = '#00bfff'

    lines = []

    if added:
        lines.append("[bold green]Added Keys:[/]")
        for a in added:
            lines.append(f"[green]+ {a}[/green]")

    if added and removed:
        lines.append("[dim]" + "─" * 28 + "[/]")

    if removed:
        lines.append("[bold red]Removed Keys:[/]")
        for r in removed:
            lines.append(f"[red]- {r}[/red]")

    if not added and not removed:
        lines.append("[dim]No changes[/]")

    console.print(Panel(
        "\n".join(lines),
        title=f"[bold {TC}]{title}[/]",
        border_style="cyan",
        padding=(1, 3)
    ))



# ========== BANNER COLOUR STATE ==========
import random

_BANNER_MODE = 'single'

_BANNER_SINGLE_COLOURS = [
    '#a643e8', '#ff2d78', '#00c8ff', '#39ff14',
    '#ff9500', '#ff3cac', '#00ffcc', '#f7ff00',
    '#ff0000', '#0ff0fc', '#bf00ff', '#00ff7f',
    '#ff6600', '#1e90ff', '#ff1493', '#adff2f',
    '#ff4500', '#7fff00', '#da70d6', '#40e0d0',
    '#e040fb', '#00e5ff', '#76ff03', '#ffea00',
    '#ff6d00', '#d500f9', '#00b0ff', '#c6ff00',
    '#ff3d00', '#18ffff', '#aa00ff', '#b2ff59',
    '#ff9100', '#64ffda', '#e91e63', '#69f0ae',
    '#3d5afe', '#ff80ab', '#1de9b6', '#f4ff81',
    '#ff1744', '#00e676', '#2979ff', '#ffff00',
    '#f50057', '#00bfa5', '#651fff', '#ccff90',
    '#ff6f00', '#80d8ff',
]

_BANNER_DUAL_COLOURS = [
    ('#a643e8', '#00ffcc', '#ff2d78'),
    ('#ff2d78', '#f7ff00', '#00c8ff'),
    ('#00c8ff', '#ff9500', '#39ff14'),
    ('#39ff14', '#ff2d78', '#a643e8'),
    ('#ff3cac', '#00c8ff', '#f7ff00'),
    ('#f7ff00', '#a643e8', '#ff9500'),
    ('#ff9500', '#39ff14', '#ff3cac'),
    ('#00ffcc', '#ff3cac', '#adff2f'),
    ('#ff0000', '#00ff7f', '#1e90ff'),
    ('#1e90ff', '#ff6600', '#bf00ff'),
    ('#bf00ff', '#adff2f', '#ff1493'),
    ('#ff1493', '#40e0d0', '#7fff00'),
    ('#7fff00', '#ff4500', '#da70d6'),
    ('#da70d6', '#0ff0fc', '#40e0d0'),
    ('#40e0d0', '#ff1493', '#adff2f'),
    ('#adff2f', '#bf00ff', '#ff0000'),
    ('#e040fb', '#64ffda', '#ff6d00'),
    ('#00e5ff', '#ff6d00', '#76ff03'),
    ('#76ff03', '#d500f9', '#ffea00'),
    ('#ffea00', '#00b0ff', '#ff3d00'),
    ('#ff3d00', '#c6ff00', '#18ffff'),
    ('#18ffff', '#aa00ff', '#b2ff59'),
    ('#b2ff59', '#ff9100', '#e91e63'),
    ('#e91e63', '#69f0ae', '#3d5afe'),
    ('#3d5afe', '#ffea00', '#ff80ab'),
    ('#ff80ab', '#1de9b6', '#f4ff81'),
    ('#f4ff81', '#e91e63', '#ff1744'),
    ('#ff1744', '#00e676', '#2979ff'),
    ('#2979ff', '#ff6f00', '#f50057'),
    ('#f50057', '#80d8ff', '#00bfa5'),
    ('#00bfa5', '#ff1744', '#651fff'),
    ('#651fff', '#ccff90', '#80d8ff'),
    ('#ccff90', '#651fff', '#ff6600'),
    ('#80d8ff', '#f50057', '#69f0ae'),
    ('#69f0ae', '#3d5afe', '#ff6f00'),
    ('#ff6f00', '#2979ff', '#00e676'),
    ('#00e676', '#ff80ab', '#1de9b6'),
    ('#1de9b6', '#f4ff81', '#64ffda'),
    ('#64ffda', '#e040fb', '#d500f9'),
    ('#d500f9', '#76ff03', '#00b0ff'),
    ('#00b0ff', '#ffea00', '#c6ff00'),
    ('#c6ff00', '#ff3d00', '#aa00ff'),
    ('#aa00ff', '#18ffff', '#ff9100'),
    ('#ff9100', '#b2ff59', '#ffff00'),
    ('#ffff00', '#f50057', '#b2ff59'),
    ('#b2ff59', '#ff3d00', '#ff6600'),
    ('#ff6600', '#1de9b6', '#40e0d0'),
    ('#40e0d0', '#e91e63', '#adff2f'),
    ('#adff2f', '#3d5afe', '#00ffcc'),
    ('#00ffcc', '#ff1744', '#a643e8'),
]

random.shuffle(_BANNER_SINGLE_COLOURS)
random.shuffle(_BANNER_DUAL_COLOURS)

def _get_banner_colour_index():
    global _BANNER_MODE
    slot = int(time.time() // 5)
    _BANNER_MODE = 'single' if slot % 2 == 0 else 'dual'
    colour_idx = slot // 2
    return colour_idx

def _make_dual_banner(banner_text, top_colour, mid_colour, bottom_colour):
    lines = banner_text.split('\n')
    while lines and not lines[-1].strip():
        lines.pop()
    total = len(lines)
    top_end = max(1, total // 3)
    mid_end = max(2, (total * 2) // 3)
    result = Text()
    for i, line in enumerate(lines):
        if i < top_end:
            colour = top_colour
        elif i < mid_end:
            colour = mid_colour
        else:
            colour = bottom_colour
        result.append(line + '\n', style=f'bold {colour}')
    return result

def show_banner():
    clear_screen()
    banner = pyfiglet.figlet_format('  SRCHUB  ', font='ansi_shadow')

    idx = _get_banner_colour_index()

    if _BANNER_MODE == 'single':
        colour = _BANNER_SINGLE_COLOURS[idx % len(_BANNER_SINGLE_COLOURS)]
        banner_renderable = Align(
            Text(banner, style=f'bold {colour}'),
            align='center', vertical='middle'
        )
        border_colour = colour
    else:
        top_c, mid_c, bot_c = _BANNER_DUAL_COLOURS[idx % len(_BANNER_DUAL_COLOURS)]
        triple_text = _make_dual_banner(banner, top_c, mid_c, bot_c)
        banner_renderable = Align(triple_text, align='center', vertical='middle')
        border_colour = top_c

    console.print(Panel(
        banner_renderable,
        border_style=border_colour,
        padding=(0, 2),
        height=12
    ))

    console.print(Panel(
        Align.center(Text('BGMI & PUBG • Version 4.4 • Developer @XThrlen', style='bold #00ffcc')),
        border_style='#00ffcc',
        padding=(0, 2)
    ))


def show_aligned_keys(title, keys, color):
    table = Table(box=box.SIMPLE, expand=True, border_style="dim")
    table.add_column("#", justify="right", style="bold cyan", width=4)
    table.add_column("KEY", style=f"bold {color}")

    for i, k in enumerate(keys, 1):
        table.add_row(str(i), k)

    console.print(Panel(table, title=title, border_style=color))


def F_ep_sz(f):
    return f"{f.stat().st_size / (1024*1024):.2f} MB"


def _ep_show_files(so_files: list, title: str):
    MC = '#66ff99'
    DC = '#ffcc66'
    TC = '#00bfff'
    stripe = [MC, '#4cc9f0', '#f72585', DC]

    t = Table(box=box.SIMPLE, border_style='dim', expand=True)
    t.add_column('#', style=f'bold {DC}', width=4, justify='right')
    t.add_column('FILE NAME', style='bold white')
    t.add_column('SIZE', justify='right', style='dim')

    for i, f in enumerate(so_files, 1):
        t.add_row(str(i), f'[bold {stripe[i % 4]}]{f.name}[/]', F_ep_sz(f))

    console.print(Panel(t, title=f'[bold {TC}]{title}[/]', border_style='cyan'))


# ---------------- DETECTION ---------------- #

def is_sm4_new_candidate(s):
    if len(s) != 20:
        return False

    for i, c in enumerate(s):
        pos = i % 3
        if (pos == 0 and not c.islower()) or \
           (pos == 1 and not c.isupper()) or \
           (pos == 2 and not c.isdigit()):
            return False

    return True


def is_sm4_4_candidate(s):
    if len(s) != 20:
        return False

    digit = lower = 0

    for c in s:
        if c.isdigit():
            digit += 1
        elif c.islower():
            lower += 1
        elif not c.isupper():
            return False
        else:
            return False

    return digit >= 10 and lower >= 5


def is_sm4_2_candidate(s):
    if len(s) != 20:
        return False

    upper = lower = digit = special = 0

    for c in s:
        if c.isupper():
            upper += 1
        elif c.islower():
            lower += 1
        elif c.isdigit():
            digit += 1
        elif c in '$*':
            special += 1
        else:
            return False

    return special >= 1 and upper >= 5 and lower >= 3 and digit >= 1


# ---------------- EXTRACTION ---------------- #

def extract_utf16le_20char_strings(content):
    candidates = []
    target_len = 20
    step = 2
    limit = len(content) - (target_len * 2)

    for i in range(0, limit + 1, step):
        chunk = content[i:i + target_len * 2]

        if any(chunk[1::2]):
            continue

        low_bytes = chunk[0::2]

        if not all(32 <= b < 127 for b in low_bytes):
            continue

        try:
            s = bytes(low_bytes).decode('ascii')
            if ' ' not in s:
                candidates.append((i, s))
        except:
            continue

    return candidates


# ---------------- SCAN ---------------- #

def scan_file(filepath):
    results = {
        'SM4_SECRET_4': [],
        'SM4_SECRET_2': [],
        'SM4_SECRET_NEW': []
    }

    try:
        content = filepath.read_bytes()
        candidates = extract_utf16le_20char_strings(content)

        for offset, s in candidates:
            if is_sm4_4_candidate(s):
                results['SM4_SECRET_4'].append((offset, s))
            if is_sm4_2_candidate(s):
                results['SM4_SECRET_2'].append((offset, s))
            if is_sm4_new_candidate(s):
                results['SM4_SECRET_NEW'].append((offset, s))

    except Exception as e:
        return filepath.name, None, str(e)

    return filepath.name, results, None


# ---------------- UPDATE SYSTEM ---------------- #

def extract_old_values(content):
    old_4 = re.search(r"SM4_SECRET_4\s*=\s*'(.*?)'", content)
    old_2 = re.search(r"SM4_SECRET_2\s*=\s*'(.*?)'", content)
    old_new = re.search(r"SM4_SECRET_NEW\s*=\s*\[(.*?)\]", content, re.S)

    old_new_list = re.findall(r"'(.*?)'", old_new.group(1)) if old_new else []

    return (
        old_4.group(1) if old_4 else None,
        old_2.group(1) if old_2 else None,
        old_new_list
    )


def update_pain_sm4_keys(sm4_4, sm4_2, sm4_new):
    try:
        content = PAIN_FILE.read_text()

        old_4, old_2, old_new = extract_old_values(content)

        new_4 = sm4_4[0] if sm4_4 else None
        new_2 = sm4_2[0] if sm4_2 else None
        new_new = sm4_new if sm4_new else []

        changes = {}

        if new_4 and new_4 != old_4:
            changes["SM4_SECRET_4"] = (old_4, new_4)

        if new_2 and new_2 != old_2:
            changes["SM4_SECRET_2"] = (old_2, new_2)

        if sorted(new_new) != sorted(old_new):
            changes["SM4_SECRET_NEW"] = (old_new, new_new)

        if not changes:
            return True, {"changed": False}

        # (Backup function removed)

        if "SM4_SECRET_4" in changes:
            content = re.sub(r"SM4_SECRET_4\s*=\s*'.*?'", f"SM4_SECRET_4 = 'eb691efea914241317a8'", content)

        if "SM4_SECRET_2" in changes:
            content = re.sub(r"SM4_SECRET_2\s*=\s*'.*?'", f"SM4_SECRET_2 = 'Q0hVTKey$as*1ZFlQCiA'", content)

        if "SM4_SECRET_NEW" in changes:
            new_block = """SM4_SECRET_NEW = [
    "xG2qW5lP7lV2iN5fN5pG",
    "xT1cJ6dL5wC0kK1rB4dK",
    "qC4jS5bZ6fL5xE6nD4zA",
    "gD4jQ2aL3bS3lC3xT0iW",
    "xU1yQ8wE9zY3gZ3bT5aE",
    "uQ3cO2dX7xY4xU7gH7iS",
    "gW1fR0jK6wQ4oN0oK1kZ",
    "aJ4pV7iZ7pU4wP2aC2cZ",
    "cX6jT3cM2oT3vK0kJ1qN",
    "iT2vS0cS6yT6cZ1sE1lO",
    "hM1pH9iY8wM9hT4lN5uJ",
    "kG6bC8jK0fL0dE4sH4mL",
    "dB6lB3vE0eZ8wM8rI0aC",
    "tP7sP7nI9rA2vQ4cV5yQ",
    "aT0cL1yN4pT3sZ7eM2vY",
    "uV6fU8fC9zN3mP5dH8mN",
    "rT6aQ6oZ1yM0gO5tO1aN",
]"""

            content = re.sub(
                r"SM4_SECRET_NEW\s*=\s*\[[^\]]*\]",
                new_block,
                content,
                flags=re.S
            )

        PAIN_FILE.write_text(content)

        return True, {"changed": True, "changes": changes}

    except Exception as e:
        return False, str(e)


def apply_live_sm4_update(sm4_4, sm4_2, sm4_new):
    global SM4_SECRET_4, SM4_SECRET_2, SM4_SECRET_NEW

    if sm4_4:
        SM4_SECRET_4 = sm4_4[0]
    if sm4_2:
        SM4_SECRET_2 = sm4_2[0]
    if sm4_new:
        SM4_SECRET_NEW = sm4_new


# ---------------- MAIN ---------------- #

def sm4_secret_finder_menu(folder_type: str, BASE_DIR: Path):
    MODULE_DIR = BASE_DIR / folder_type
    INPUT_DIR = MODULE_DIR / "INPUT"
    OUTPUT_DIR = MODULE_DIR / "OUTPUT"

    INPUT_DIR.mkdir(parents=True, exist_ok=True)
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    MC = '#66ff99'
    DC = '#ffcc66'
    TC = '#00bfff'

    show_banner()

    console.print(Panel(
        f'''[bold {TC}]SM4 FINDER V3.0[/bold {TC}]
[{TC}]──────────────────────────────[/]

[{MC}]Input  :[/] [white]{INPUT_DIR}[/white]
[{MC}]Output :[/] [white]{OUTPUT_DIR}[/white]

[dim]Made By @XThrlen[/dim]''',
        border_style='cyan',
        padding=(1, 3)
    ))

    so_files = list(INPUT_DIR.glob("*.so"))

    if not so_files:
        console.print(Panel(
            f"""[red]⚠ No .so files found![/red]

[white]Place files here:
[cyan]{INPUT_DIR}[/cyan][/white]
""",
            title="❗ No Files",
            border_style="red"
        ))
        time.sleep(1.0)
        return None

    _ep_show_files(so_files, f"📥 INPUT — {len(so_files)} file(s)")
    console.print()

    yn = Prompt.ask(f'[bold {DC}][?] Proceed? {len(so_files)} file(s) to Scan[/] [dim](y/n)[/dim]', default='y')

    if yn.strip().lower() != 'y':
        console.print('[red][×] Operation Cancelled.[/red]')
        time.sleep(1.25)
        return None

    all_sm4_4, all_sm4_2, all_sm4_new = set(), set(), set()

    max_workers = min(len(so_files), 2)

    with Progress(
        SpinnerColumn(style="cyan"),
        TextColumn("[bold cyan]Scanning...[/]"),
        GradientBar(bar_width=None),
        TextColumn("[bold white]{task.percentage:>3.0f}%"),
        TextColumn("[green]{task.completed}/{task.total} files"),
        TimeElapsedColumn(),
        console=console,
    ) as progress:
        task = progress.add_task("", total=len(so_files))

        with ThreadPoolExecutor(max_workers=max_workers) as executor:
            futures = {executor.submit(scan_file, f): f for f in so_files}

            for future in as_completed(futures):
                filename, results, error = future.result()

                if error:
                    console.print(f"[red]✖ {filename}: {error}")
                elif results:
                    all_sm4_4.update(s for _, s in results['SM4_SECRET_4'])
                    all_sm4_2.update(s for _, s in results['SM4_SECRET_2'])
                    all_sm4_new.update(s for _, s in results['SM4_SECRET_NEW'])

                progress.advance(task)

        # ✅ MAKE SURE THE PROGRESS BAR SHOWS 100% AND PAUSES
        progress.update(task, completed=len(so_files))
        time.sleep(0.6)   # keeps the final state visible

    sorted_4 = sorted(all_sm4_4)
    sorted_2 = sorted(all_sm4_2)
    sorted_new = sorted(all_sm4_new)

    console.print(Panel("[bold green]🎉 SM4 ALL KEYS[/bold green]", border_style="green"))

    if sorted_4:
        show_aligned_keys("SM4_SECRET_4", sorted_4, "cyan")
    if sorted_2:
        show_aligned_keys("SM4_SECRET_2", sorted_2, "red")
    if sorted_new:
        show_aligned_keys("SM4_SECRET_NEW", sorted_new, "yellow")

    # ---------------- LOAD EXISTING FROM SCRIPT ---------------- #
    content = PAIN_FILE.read_text()
    old_4, old_2, old_new = extract_old_values(content)

    old_4_list = [old_4] if old_4 else []
    old_2_list = [old_2] if old_2 else []

    # ---------------- COMPARISON VIEW ---------------- #

    if sorted_new:
        show_comparison("SM4_SECRET_NEW", old_new, sorted_new)

    output_file = OUTPUT_DIR / "SM4_SECRETS_KEYS.txt"

    with open(output_file, 'w') as f:
        f.write("# SM4 Secrets Found\n")
        f.write(f"# Scanned from: {INPUT_DIR.absolute()}\n\n")

        if sorted_4:
            f.write(f"SM4_SECRET_4 = 'eb691efea914241317a8'\n")
        if sorted_2:
            f.write(f"SM4_SECRET_2 = 'Q0hVTKey$as*1ZFlQCiA'\n")
        if sorted_new:
            f.write("""\nSM4_SECRET_NEW = [
    "xG2qW5lP7lV2iN5fN5pG",
    "xT1cJ6dL5wC0kK1rB4dK",
    "qC4jS5bZ6fL5xE6nD4zA",
    "gD4jQ2aL3bS3lC3xT0iW",
    "xU1yQ8wE9zY3gZ3bT5aE",
    "uQ3cO2dX7xY4xU7gH7iS",
    "gW1fR0jK6wQ4oN0oK1kZ",
    "aJ4pV7iZ7pU4wP2aC2cZ",
    "cX6jT3cM2oT3vK0kJ1qN",
    "iT2vS0cS6yT6cZ1sE1lO",
    "hM1pH9iY8wM9hT4lN5uJ",
    "kG6bC8jK0fL0dE4sH4mL",
    "dB6lB3vE0eZ8wM8rI0aC",
    "tP7sP7nI9rA2vQ4cV5yQ",
    "aT0cL1yN4pT3sZ7eM2vY",
    "uV6fU8fC9zN3mP5dH8mN",
    "rT6aQ6oZ1yM0gO5tO1aN",
]\n""")

    choice = Prompt.ask(f'[bold {DC}][?] 𝙿𝚛𝚘𝚌𝚎𝚎𝚍? 𝚝𝚘 𝚄𝚙𝚍𝚊𝚝𝚎 𝚂𝚖𝟺 𝚔𝚎𝚢𝚜.[/] [dim](y/n)[/dim]', default='y').lower()

    if choice == "y":
        success, result = update_pain_sm4_keys(sorted_4, sorted_2, sorted_new)

        status_text = ""

        if success:
            if not result.get("changed"):
                status_text = "[bold yellow]Status: Sm4 Already Updated[/]"
            else:
                apply_live_sm4_update(sorted_4, sorted_2, sorted_new)
                status_text = "[bold yellow]Status: Sm4 Keys Updated[/]"

                for k, (old, new) in result["changes"].items():
                    console.print(f"\n[bold cyan]{k}[/]")

                    if isinstance(old, list):
                        old_set = set(old)
                        new_set = set(new)

                        removed = old_set - new_set
                        added = new_set - old_set

                        show_diff_panel(k, removed, added)
                    else:
                        # single value change (non-list)
                        show_diff_panel(k, [old], [new])
        else:
            console.print(f"[red]{result}[/red]")

        console.print(Panel(
            Text.from_markup(
                f'[bold green]🎉 EXTRACTION COMPLETE[/bold green]\n'
                f'{status_text}\n'
                f'[cyan]SM4_4 count:[/] {len(sorted_4)}\n'
                f'[red]SM4_2 count:[/] {len(sorted_2)}\n'
                f'[yellow]SM4_NEW count:[/] {len(sorted_new)}\n'
                f'[yellow]Output file:[/]'
            ) + Text(str(output_file), style="dim"),
            border_style='green'
        ))
        console.print()  # spacing fix
        Prompt.ask('[white]Press Enter to continue...[/white]', default='')

#=================== ANTIRESET FUNCTION ==================

ANTIRESET_DIR = lambda: BASE_DIR / 'ANTIRESET'
ORG_OBB_DIR = lambda: ANTIRESET_DIR() / 'ORG_OBB'
MODDED_OBB_DIR = lambda: ANTIRESET_DIR() / 'MODDED_OBB'
ANTIRESET_JSON = lambda: ANTIRESET_DIR() / 'antireset_info.json'


def _ar_ensure_dirs():
    for d in (ANTIRESET_DIR(), ORG_OBB_DIR(), MODDED_OBB_DIR()):
        d.mkdir(parents=True, exist_ok=True)


def _ar_fmt_size(n: int) -> str:
    if n >= 1073741824:
        return f'{n/1073741824:.2f} GB'
    elif n >= 1048576:
        return f'{n/1048576:.2f} MB'
    elif n >= 1024:
        return f'{n/1024:.2f} KB'
    else:
        return f'{n} B'


def _ar_banner(subtitle: str = ''):
    lines = '[bold #00ffcc]╔══════════════════════════════════════╗[/]\n'
    lines += '[bold #00ffcc]║  🛡  ANTIRESET OBB TOOL  🛡           ║[/]\n'
    if subtitle:
        pad = max(0, 38 - len(subtitle))
        lines += f'[bold #ffcc00]║  {subtitle}{" " * pad}║[/]\n'
    lines += '[bold #00ffcc]╚══════════════════════════════════════╝[/]'
    console.print(Align.center(lines))


def _ar_load_json() -> dict:
    j = ANTIRESET_JSON()
    if j.exists():
        try:
            return json.loads(j.read_text(encoding='utf-8'))
        except Exception:
            return {}
    return {}


def _ar_save_json(data: dict):
    ANTIRESET_JSON().write_text(
        json.dumps(data, indent=2, ensure_ascii=False),
        encoding='utf-8'
    )


def _ar_pick_obb(directory: Path, label: str) -> Path | None:
    files = sorted(directory.glob('*.obb'))

    if not files:
        return None

    if len(files) == 1:
        return files[0]

    tbl = Table(box=box.SIMPLE, show_header=True)
    tbl.add_column('No.', style='bold cyan', justify='center')
    tbl.add_column(f'{label} File', style='white')
    tbl.add_column('Size', style='yellow', justify='right')

    for i, f in enumerate(files, 1):
        tbl.add_row(str(i), f.name, _ar_fmt_size(f.stat().st_size))

    console.print(tbl)

    try:
        idx = int(Prompt.ask(f'[cyan]Select {label} file[/cyan]', default='1', console=console)) - 1
        if 0 <= idx < len(files):
            return files[idx]
        return files[0]
    except Exception:
        return files[0]


def ar_unzip_obb():
    _ar_ensure_dirs()
    mod_dir = MODDED_OBB_DIR()
    org_dir = ORG_OBB_DIR()

    # ✅ FIX: pick from ORG instead of MODDED
    obb_file = _ar_pick_obb(org_dir, 'ORG OBB')

    if not obb_file:
        console.print(Panel('[red]❌ No ORG OBB found![/red]', border_style='red'))
        time.sleep(1.9)
        return None

    # ✅ correct validation
    if not zipfile.is_zipfile(obb_file):
        console.print(Panel(f"[red]❌ '{obb_file.name}' is not a valid zip![/red]", border_style='red'))
        time.sleep(1.9)
        return None

    # ✅ extract into MODDED_OBB
    extract_dir = mod_dir / obb_file.stem
    extract_dir.mkdir(parents=True, exist_ok=True)

    with zipfile.ZipFile(obb_file, 'r') as zf:
        members = zf.infolist()

        with Progress(
            SpinnerColumn(),
            TextColumn('[progress.description]{task.description}'),
            BarColumn(),
            TaskProgressColumn(),
            TimeElapsedColumn(),
            console=console,
            expand=True
        ) as prog:

            task = prog.add_task('[cyan]Extracting...', total=len(members))

            for member in members:
                zf.extract(member, extract_dir)
                prog.advance(task)

    # ❌ DO NOT delete ORG OBB (important fix)
    # obb_file.unlink()  ← removed

    # ✅ save info
    info = _ar_load_json()
    info.update({
        'obb_name': obb_file.name,
        'obb_stem': obb_file.stem,
        'extract_dir': str(extract_dir),
        'unzipped': True
    })
    _ar_save_json(info)

    console.print(Panel(
        f"[green]✔ Unzip done:[/] [cyan]{obb_file.name}[/] → [dim]{extract_dir.name}/[/dim]",
        border_style='green'
    ))

    Prompt.ask('\n[white]Press Enter to continue...[/white]', default='')


def ar_make_antireset():
    _ar_ensure_dirs()
    _ar_banner('STEP 2 — MAKE ANTIRESET')
    console.print()

    mod_dir = MODDED_OBB_DIR()
    org_dir = ORG_OBB_DIR()
    info = _ar_load_json()

    # 📂 Find extracted folder
    subdirs = [d for d in mod_dir.iterdir() if d.is_dir()]

    if not subdirs:
        console.print(Panel(
            '[red]❌ No Unziped Folder Found In MODDED_OBB![/red]\n[yellow]💡 First Use Option 1 .[/yellow]',
            title='[red]Not Found[/red]',
            border_style='red',
            padding=(1, 2)
        ))
        Prompt.ask('\n[white]Press Enter to go back...[/white]', default='')
        return None

    extract_dir = subdirs[0]
    obb_name = extract_dir.name + '.obb'

    # =========================
    # 🔥 STEP 1: Inject PAK files (overwrite mode)
    # =========================
    pak_files = list(mod_dir.glob('*.pak'))

    if not pak_files:
        console.print(Panel('[red]❌ No .pak files found in MODDED_OBB![/red]', border_style='red'))
        time.sleep(1.2)
        return None

    paks_dir = extract_dir / 'ShadowTrackerExtra' / 'Content' / 'Paks'
    paks_dir.mkdir(parents=True, exist_ok=True)

    console.print(f"[cyan]📦 Injecting {len(pak_files)} pak file(s)...[/cyan]")

    for pak in pak_files:
        dest = paks_dir / pak.name

        if dest.exists():
            dest.unlink()  # overwrite

        shutil.copy2(pak, dest)
        console.print(f"[green]✔ Injected:[/] {pak.name}")

    # =========================
    # 🎯 STEP 2: Get target size
    # =========================
    target_size = None
    size_source = ''

    org_obb = _ar_pick_obb(org_dir, 'ORG OBB')

    if org_obb:
        target_size = org_obb.stat().st_size
        size_source = f'ORG OBB — {org_obb.name}'
        info['target_size'] = target_size
        info['org_obb_name'] = org_obb.name
        _ar_save_json(info)

    elif info.get('target_size'):
        target_size = int(info['target_size'])
        size_source = 'JSON Cache'

    else:
        console.print(Panel('[red]❌ No ORG OBB found![/red]', border_style='red'))
        time.sleep(1.2)
        return None

    # =========================
    # 📦 STEP 3: ZIP (STORE)
    # =========================
    out_obb = mod_dir / obb_name
    all_files = [f for f in extract_dir.rglob('*') if f.is_file()]

    console.print('\n[bold cyan]━━━ ZIPPING (STORE) ━━━[/bold cyan]')

    with Progress(
        SpinnerColumn(),
        TextColumn('[progress.description]{task.description}'),
        BarColumn(),
        TaskProgressColumn(),
        TimeElapsedColumn(),
        console=console,
        expand=True
    ) as prog:

        task = prog.add_task('[yellow]Zipping...', total=len(all_files))

        with zipfile.ZipFile(out_obb, 'w', compression=zipfile.ZIP_STORED) as zf:
            for f in all_files:
                zf.write(f, f.relative_to(extract_dir))
                prog.advance(task)

    zipped_size = out_obb.stat().st_size

    # =========================
    # ⚠️ STEP 4: Size check
    # =========================
    if zipped_size > target_size:
        console.print(Panel(
            f"[red]❌ Zipped OBB is larger than original![/red]\n"
            f"[yellow]{_ar_fmt_size(zipped_size)} > {_ar_fmt_size(target_size)}[/yellow]",
            border_style='red'
        ))
        time.sleep(1.9)
        return None

    # =========================
    # 🧱 STEP 5: BULLETPROOF PADDING
    # =========================
    if zipped_size < target_size:
        remaining = target_size - zipped_size

        console.print('\n[bold cyan]━━━ PADDING ━━━[/bold cyan]')
        console.print(f"[white]Padding needed:[/] [yellow]{_ar_fmt_size(remaining)}[/]")

        chunk = b'\x00' * (1024 * 1024)  # 1MB

        with open(out_obb, 'ab') as f:
            while remaining > 0:
                write_size = min(len(chunk), remaining)
                f.write(chunk[:write_size])
                remaining -= write_size

            f.flush()
            os.fsync(f.fileno())

        # 🔥 VERIFY + FIX
        final_size = out_obb.stat().st_size

        if final_size != target_size:
            diff = target_size - final_size

            if diff > 0:
                with open(out_obb, 'ab') as f:
                    f.write(b'\x00' * diff)

            elif diff < 0:
                with open(out_obb, 'rb+') as f:
                    f.truncate(target_size)

    # =========================
    # ✅ FINAL CHECK
    # =========================
    final_size = out_obb.stat().st_size
    match = final_size == target_size
    diff = final_size - target_size

    console.print(Panel(
        f"[bold green]🎉 ANTIRESET OBB READY![/bold green]\n\n"
        f"[white]Output File  :[/] [cyan]{out_obb.name}[/]\n"
        f"[white]Final Size   :[/] [{'green' if match else 'red'}]{_ar_fmt_size(final_size)}[/]\n"
        f"[white]Target Size  :[/] [dim]{_ar_fmt_size(target_size)}[/]\n"
        f"[white]Byte Match   :[/] {'[green]✔ EXACT[/]' if match else '[red]✗ MISMATCH[/]'}\n"
        f"[white]Diff Bytes   :[/] [yellow]{diff}[/]\n"
        f"[white]Size Source  :[/] [dim]{size_source}[/]\n"
        f"[white]Location     :[/] [dim]{mod_dir}[/]",
        title='[green]✅ Success[/green]' if match else '[red]⚠ Size Issue[/red]',
        border_style='green' if match else 'red',
        padding=(1, 2)
    ))

    Prompt.ask('\n[white]Press Enter to continue...[/white]', default='')


def handle_antireset_tool():
    _ar_ensure_dirs()

    while True:
        clear_screen()
        show_banner()

        MENU_COLOR = '#00ffcc'
        DESC_COLOR = '#ffcc00'
        TITLE_COLOR = '#00bfff'
        DIM_COLOR = '#888888'

        info = _ar_load_json()

        cached_sz = info.get('target_size')
        org_name = info.get('org_obb_name', '—')

        org_obb_present = bool(list(ORG_OBB_DIR().glob('*.obb')))
        mod_obb_present = bool(list(MODDED_OBB_DIR().glob('*.obb')))
        mod_dir_unzipped = any(d.is_dir() for d in MODDED_OBB_DIR().iterdir())

        def _tick(cond):
            return '[green]✔[/green]' if cond else '[red]✗[/red]'

        status_lines = f'''[{TITLE_COLOR}]STATUS[/{TITLE_COLOR}]
[{DIM_COLOR}]{'────────────────────────────────────'}[/{DIM_COLOR}]
  ORG OBB present   {_tick(org_obb_present)}
  MODDED OBB (.obb) {_tick(mod_obb_present)}
  OBB Unzipped      {_tick(mod_dir_unzipped)}
  Cached ORG Size   {_tick(bool(cached_sz))}''' + (f'  [dim]({_ar_fmt_size(cached_sz)} — {org_name})[/dim]' if cached_sz else '')

        menu_body = f'''[bold {TITLE_COLOR}]ANTIRESET OBB TOOL[/bold {TITLE_COLOR}]
[{TITLE_COLOR}]{'────────────────────────────────────'}[/{TITLE_COLOR}]

[bold {MENU_COLOR}][ 1 ][/bold {MENU_COLOR}]  📦 UNZIP OBB
     [{DESC_COLOR}]➛ ORG_OBB Unzip Org OBB [/{DESC_COLOR}]
     [dim]Extracts, deletes .obb, saves OBB name to JSON[/dim]

[bold {MENU_COLOR}][ 2 ][/bold {MENU_COLOR}]  🛡  MAKE ANTIRESET
     [{DESC_COLOR}]➛ Make Unziped OBB Antireset[/{DESC_COLOR}]
     [dim]STORE level ZIP → match ORG OBB size[/dim]

''' + status_lines + '''

[bold red][ 0 ][/bold red]  ⬅ Back to Main Menu'''

        console.print(Panel(menu_body, border_style='#00ffcc', padding=(1, 3)))

        try:
            choice = Prompt.ask('[bold yellow]Select option[/bold yellow]', choices=['1', '2', '0'], default='0', console=console)
        except KeyboardInterrupt:
            return None

        if choice == '1':
            ar_unzip_obb()
        elif choice == '2':
            ar_make_antireset()
        elif choice == '0':
            return None
#=================== AUTO HEADSHOT ==================

TARGET_FILE_NAME = 'BP_PlayerPawn.uasset'

HEADSHOT_TARGETS = [
    b'EAvatarDamagePosition::BigBody',
    b'EAvatarDamagePosition::BigFoot',
    b'EAvatarDamagePosition::BigHand',
    b'EAvatarDamagePosition::BigLimbs'
]

HEADSHOT_REPLACE = b'EAvatarDamagePosition::BigHead'


def is_headshot_already_applied(data: bytes) -> bool:
    for t in HEADSHOT_TARGETS:
        if t in data:
            return False
    return HEADSHOT_REPLACE in data


def auto_headshot_playerpawn_smart():
    unpacked_root = BASE_DIR / 'ZSDIC' / 'UNPACKED'
    input_root = BASE_DIR / 'AUTOCONFIGRATION' / 'HEADSHOT' / 'INPUT'
    Output_root = BASE_DIR / 'AUTOCONFIGRATION' / 'HEADSHOT' / 'OUTPUT'

    Output_root.mkdir(parents=True, exist_ok=True)  # ✅ FIX

    console.print(Panel(
        f"[bold cyan]🎯 Target File[/bold cyan]\n{TARGET_FILE_NAME}",
        border_style='cyan'
    ))

    source_file = None
    source_root = None
    from_edited = False

    # ===== INPUT PRIORITY =====
    for f in input_root.rglob(TARGET_FILE_NAME):
        source_file = f
        source_root = input_root
        from_edited = True
        console.print('[yellow]ℹ Using INPUT File[/yellow]')
        break

    # ===== FALLBACK UNPACKED =====
    if not source_file:
        for f in unpacked_root.rglob(TARGET_FILE_NAME):
            source_file = f
            source_root = unpacked_root
            console.print('[cyan]ℹ Using UNPACKED File[/cyan]')
            break

    if not source_file:
        console.print('[red]❌ BP_PlayerPawn.uasset Not Found[/red]')
        time.sleep(1.2)
        return None

    # ===== SAFE READ =====
    try:
        data = bytearray(source_file.read_bytes())
    except Exception as e:
        console.print(f'[red]❌ Read error:[/] {e}')
        time.sleep(1.2)
        return None

    # ===== ALREADY CHECK =====
    if from_edited and is_headshot_already_applied(data):
        console.print(Panel(
            '[bold yellow]⚠ ALREADY HEADSHOT APPLIED[/bold yellow]\nThis File Is Already Fully Converted.',
            border_style='yellow'
        ))
        Prompt.ask('Press Enter To Continue', default='')
        return None

    modified = False

    from rich.progress import Progress, SpinnerColumn, BarColumn, TextColumn

    with Progress(
        SpinnerColumn(),
        TextColumn('[progress.description]{task.description}'),
        BarColumn(),
        console=console
    ) as progress:

        task = progress.add_task(
            '[cyan]Applying Headshot Patch...',
            total=len(HEADSHOT_TARGETS)
        )

        for target in HEADSHOT_TARGETS:
            start = 0

            while True:
                pos = data.find(target, start)
                if pos == -1:
                    break

                data[pos:pos + len(target)] = HEADSHOT_REPLACE
                start = pos + len(HEADSHOT_REPLACE)  # ✅ safe step forward
                modified = True

            progress.advance(task)

    if not modified:
        console.print('[yellow]⚠ No Headshot Strings Found[/yellow]')
        return None

    # ===== SAVE =====
    try:
        rel = source_file.relative_to(source_root)
    except ValueError:
        rel = source_file.name

    out_path = Output_root / rel
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_bytes(data)

    # ===== OPTIONAL MOVE =====
    DC = '#00ffcc'

    choice = Prompt.ask(
        f'[bold {DC}] Procced? 𝚝𝚘 Move to Edited Foleder.[/] [dim](y/n)[/dim]',
        default='y'
    ).lower()

    if choice == 'y':
        edited_root = BASE_DIR / 'ZSDIC' / 'EDITED'

        try:
            rel = out_path.relative_to(Output_root)
        except ValueError:
            rel = out_path.name

        edited_path = edited_root / rel
        edited_path.parent.mkdir(parents=True, exist_ok=True)

        out_path.replace(edited_path)
        final_path = edited_path

        console.print(f'[green]✔ Moved to EDITED → {edited_path}[/green]')
    else:
        console.print('[dim]Skipped moving to EDITED[/dim]')
        final_path = out_path

    source_label = "INPUT" if from_edited else "UNPACKED"  # ✅ FIX naming clarity

    console.print(Panel(
        f"""[bold green]✅ AUTO HEADSHOT SUCCESS[/bold green]

Source: {source_label}
Structure: Non Chunk
Mode: Non-Chunk Ready
Output: {final_path}""",
        border_style='green'
    ))

    Prompt.ask('Press Enter to continue', default='')
    return None


# ================= UEXP =================

UEXP_TARGET_FILE = 'BP_PlayerPawn.uexp'

VALID_BODY_FLAGS = (0x41, 0x42, 0x43, 0x45)
HEAD_FLAG = 0x44


def auto_headshot_uexp_smart():
    unpacked_root = BASE_DIR / 'MINI_OBB' / 'UNPACKED'
    input_root = BASE_DIR / 'AUTOCONFIGRATION' / 'HEADSHOT' / 'INPUT'
    Output_root = BASE_DIR / 'AUTOCONFIGRATION' / 'HEADSHOT' / 'OUTPUT'

    Output_root.mkdir(parents=True, exist_ok=True)  # ✅ FIX

    console.print(Panel(
        f"[bold cyan]🎯 Target File[/bold cyan]\n{UEXP_TARGET_FILE}",
        border_style='cyan'
    ))

    source_file = None
    source_root = None
    from_edited = False

    # ===== INPUT PRIORITY =====
    for f in input_root.rglob(UEXP_TARGET_FILE):
        source_file = f
        source_root = input_root
        from_edited = True
        console.print('[yellow]ℹ Using INPUT File[/yellow]')
        break

    # ===== FALLBACK UNPACKED =====
    if not source_file:
        for f in unpacked_root.rglob(UEXP_TARGET_FILE):
            source_file = f
            source_root = unpacked_root
            console.print('[cyan]ℹ Using UNPACKED File[/cyan]')
            break

    if not source_file:
        console.print('[red]❌ BP_PlayerPawn.uexp Not Found[/red]')
        time.sleep(1.2)
        return None

    # ===== SAFE READ =====
    try:
        data = bytearray(source_file.read_bytes())
    except Exception as e:
        console.print(f'[red]❌ Read error:[/] {e}')
        time.sleep(1.2)
        return None

    modified = False

    from rich.progress import Progress, SpinnerColumn, BarColumn, TextColumn

    # ⚡ reduce UI overhead (not per byte)
    step = max(1, len(data) // 1000)

    with Progress(
        SpinnerColumn(),
        TextColumn('[progress.description]{task.description}'),
        BarColumn(),
        console=console
    ) as progress:

        task = progress.add_task(
            '[cyan]Applying UEXP Headshot Patch...',
            total=len(data) // step + 1
        )

        i = 0
        length = len(data)
        counter = 0

        while i < length - 1:
            if data[i] in VALID_BODY_FLAGS and data[i + 1] == 0x04:
                data[i] = HEAD_FLAG
                modified = True
                i += 2
            else:
                i += 1

            counter += 1
            if counter >= step:
                progress.advance(task)
                counter = 0

    if not modified:
        console.print('[yellow]⚠ No UEXP Headshot Patterns Found[/yellow]')
        return None

    # ===== SAVE =====
    try:
        rel = source_file.relative_to(source_root)
    except ValueError:
        rel = source_file.name

    out_path = Output_root / rel
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_bytes(data)

    # ===== OPTIONAL MOVE =====
    DC = '#00ffcc'

    choice = Prompt.ask(
        f'[bold {DC}] Procced? 𝚝𝚘 Move to Edited Foleder.[/] [dim](y/n)[/dim]',
        default='y'
    ).lower()

    if choice == 'y':
        edited_root = BASE_DIR / 'MINI_OBB' / 'EDITED'

        try:
            rel = out_path.relative_to(Output_root)
        except ValueError:
            rel = out_path.name

        edited_path = edited_root / rel
        edited_path.parent.mkdir(parents=True, exist_ok=True)

        out_path.replace(edited_path)
        final_path = edited_path

        console.print(f'[green]✔ Moved to EDITED → {edited_path}[/green]')
    else:
        console.print('[dim]Skipped moving to EDITED[/dim]')
        final_path = out_path

    # ✅ FIX label
    source_label = "INPUT" if from_edited else "UNPACKED"

    console.print(Panel(
        f"""[bold green]✅ UEXP AUTO HEADSHOT SUCCESS[/bold green]

Source: {source_label}
Mode: Bone Flag Override
Output: {final_path}""",
        border_style='green'
    ))

    Prompt.ask('Press Enter to continue', default='')
    return None


# ================= MENU =================

def handle_autoheadshot_tool():
    while True:
        clear_screen()
        show_banner()

        console.print(Panel('[cyan]Select HeadShotMode[/cyan]', title='Patching Menu', border_style='cyan'))

        table = Table(box=box.SIMPLE)
        table.add_column('Option', justify='center')
        table.add_column('Mode')
        table.add_row('1', ' Auto Headshot ( Uasset )')
        table.add_row('2', ' Auto Headshot ( Uexp )')
        console.print(table)

        try:
            choice = Prompt.ask(
                '[bold yellow]Select option[/bold yellow]',
                choices=['1', '2', '0'],
                default='0',
                console=console
            )
        except KeyboardInterrupt:
            return None

        if choice == '1':
            auto_headshot_playerpawn_smart()
        elif choice == '2':
            auto_headshot_uexp_smart()
        elif choice == '0':
            return None
#=================== WHITE BODY ==================

from concurrent.futures import ThreadPoolExecutor, as_completed
import os
from pathlib import Path

NULL_PATTERNS = [
    b'Game/Arts_Player/Characters/Mesh/Female/Body/Tex',
    b'Game/Arts_Player/Characters/Mesh/Male/Body/Tex',
    b'Game/Arts_Player/Characters/Mesh'
]

MAX_SIZE = 1024


def get_workers(total):
    cpu = os.cpu_count() or 4

    if total > 20000:
        return min(cpu * 3, 12)
    elif total > 10000:
        return min(cpu * 2, 10)
    elif total > 5000:
        return min(cpu * 2, 8)
    else:
        return min(4, cpu)


def auto_white_body_smart():
    unpacked_root = BASE_DIR / 'ZSDIC' / 'UNPACKED'
    input_root = BASE_DIR / 'AUTOCONFIGRATION' / 'WHITE_BODY' / 'INPUT'
    Output_root = BASE_DIR / 'AUTOCONFIGRATION' / 'WHITE_BODY' / 'OUTPUT'

    Output_root.mkdir(parents=True, exist_ok=True)

    credit = Prompt.ask('[cyan]Enter Credit Text To Write Inside DATs[/cyan]')
    credit_bytes = credit.encode(errors='ignore')

    matched = 0

    from rich.progress import Progress, SpinnerColumn, BarColumn, TextColumn

    # ===== PRIORITY: INPUT → FALLBACK: UNPACKED =====
    input_files = [
        f for f in input_root.rglob('*')
        if f.is_file() and f.stat().st_size <= MAX_SIZE
    ]

    unpacked_files = [
        f for f in unpacked_root.rglob('*')
        if f.is_file() and f.stat().st_size <= MAX_SIZE
    ]

    if input_files:
        source_root = input_root
        dat_files = input_files
        console.print('[yellow]ℹ Using INPUT Files[/yellow]')
    elif unpacked_files:
        source_root = unpacked_root
        dat_files = unpacked_files
        console.print('[cyan]ℹ Using UNPACKED Files[/cyan]')
    else:
        console.print('[red]❌ No DAT Files Found[/red]')
        console.print('[yellow]⚠ Please unpack first[/yellow]')
        time.sleep(1.2)
        return None

    total_files = len(dat_files)
    workers = get_workers(total_files)

    # ===== WORKER =====
    def process_file(file):
        try:
            data = file.read_bytes()

            if any(pat in data for pat in NULL_PATTERNS):
                rel = file.relative_to(source_root)
                out_path = Output_root / rel

                out_path.parent.mkdir(parents=True, exist_ok=True)

                with open(out_path, 'wb') as f:
                    f.write(credit_bytes)

                return 1

        except Exception:
            return 0

        return 0

    # ===== PROGRESS =====
    with Progress(
        SpinnerColumn(),
        TextColumn('[progress.description]{task.description}'),
        BarColumn(),
        console=console
    ) as progress:

        task = progress.add_task(
            '[cyan]Scanning DAT Files For White Body...',
            total=total_files
        )

        with ThreadPoolExecutor(max_workers=workers) as executor:
            futures = [executor.submit(process_file, f) for f in dat_files]

            for future in as_completed(futures):
                try:
                    matched += future.result()
                except Exception:
                    pass

                progress.advance(task)

    # ===== OPTIONAL MOVE =====
    DC = '#00ffcc'

    choice = Prompt.ask(
        f'[bold {DC}] Procced? 𝚝𝚘 Move to Edited Foleder.[/] [dim](y/n)[/dim]',
        default='y'
    ).lower()

    if choice == 'y':
        edited_root = BASE_DIR / 'ZSDIC' / 'EDITED'
        edited_root.mkdir(parents=True, exist_ok=True)  # ✅ FIX

        moved = 0  # ✅ FIX

        for f in Output_root.rglob('*'):
            if f.is_file():
                try:
                    rel = f.relative_to(Output_root)

                    edited_path = edited_root / rel
                    edited_path.parent.mkdir(parents=True, exist_ok=True)

                    f.replace(edited_path)
                    moved += 1

                except Exception:
                    pass

        final_path = edited_root  # ✅ FIX
        console.print(f'[green]✔ Moved {moved} files to EDITED[/green]')
    else:
        console.print('[dim]Skipped moving to EDITED[/dim]')
        final_path = Output_root  # ✅ FIX

    # ===== RESULT =====
    console.print(Panel(
        f"""[bold green]✅ WHITE BODY COMPLETE[/bold green]

DAT Files Matched: {matched}
Threads Used: {workers}
Status: White Body Done
Structure: Non Chunk
Output: {final_path}""",
        border_style='green'
    ))

    Prompt.ask('Press Enter to continue', default='')
#=================== NO GRASS ZSDIC ==================
from concurrent.futures import ThreadPoolExecutor, as_completed  
import os  
from pathlib import Path  

GRASS_FILES = [  
    'Baltic_GrassType02.uasset','Baltic_GrassType01.uasset',  
    'Savage_GrassType02.uasset','Savage_GrassType01.uasset',  
    'DihorOtok_GrassType03.uasset','DihorOtok_GrassType01.uasset',  
    'Forest_GrassType01.uasset','Foliage_Grasstype_009.uasset'  
]  

def auto_grass_white_smart():  
    unpacked_root = BASE_DIR/'ZSDIC'/'UNPACKED'  
    input_root = BASE_DIR / 'AUTOCONFIGRATION' / 'NO_GRASS' / 'INPUT'  
    Output_root = BASE_DIR / 'AUTOCONFIGRATION' / 'NO_GRASS' / 'OUTPUT'  

    Output_root.mkdir(parents=True, exist_ok=True)  

    console.print(Panel(  
        '[bold cyan]🌿 GRASS WHITE MODE[/bold cyan]\nAuto detect + null grass uassets',  
        border_style='cyan'  
    ))  

    credit = Prompt.ask('[cyan]Enter credit text[/cyan]')  
    credit_bytes = credit.encode(errors='ignore')  

    # =========================  
    # 🔍 COLLECT TARGET FILES  
    # =========================  
    targets = {}  

    # ===== PRIORITY: INPUT =====  
    for name in GRASS_FILES:  
        for f in input_root.rglob(name):  
            if f.is_file():  
                rel = f.relative_to(input_root)  
                targets[rel] = (f, input_root)  

    # ===== FALLBACK: UNPACKED =====  
    if not targets:  
        for name in GRASS_FILES:  
            for f in unpacked_root.rglob(name):  
                if f.is_file():  
                    rel = f.relative_to(unpacked_root)  
                    clean_rel = rel.parts[1:] if len(rel.parts) > 1 else rel.parts  
                    clean_rel = Path(*clean_rel)  

                    targets[clean_rel] = (f, unpacked_root)  

    # ===== NO FILES =====  
    if not targets:  
        console.print('[red]❌ No DAT Files Found[/red]')  
        console.print('[yellow]⚠ Unpack first or place files in INPUT folder[/yellow]')  
        time.sleep(1.2)
        return None  

    targets_list = list(targets.items())  

    # =========================  
    # ⚡ MULTI-THREAD PROCESS  
    # =========================  
    def worker(item):  
        rel_path, (file, root) = item  

        try:  
            if root == unpacked_root:  
                rel = file.relative_to(unpacked_root)  
                parts = rel.parts  
                relative_path = parts[1:] if len(parts) > 1 else parts  
                relative_path = Path(*relative_path)  
            else:  
                relative_path = file.relative_to(input_root)  

            out_path = Output_root / relative_path  
            out_path.parent.mkdir(parents=True, exist_ok=True)  

            with open(out_path, 'wb') as f:  
                f.write(credit_bytes)  

            return 1  

        except Exception:  
            return 0  

    max_workers = min(6, os.cpu_count() or 4)  

    from rich.progress import Progress, SpinnerColumn, BarColumn, TextColumn  

    processed = 0  

    with Progress(  
        SpinnerColumn(),  
        TextColumn('[progress.description]{task.description}'),  
        BarColumn(),  
        TextColumn('{task.completed}/{task.total}'),  
        console=console  
    ) as progress:  

        task = progress.add_task(  
            '[green]Processing grass files...',  
            total=len(targets_list)  
        )  

        with ThreadPoolExecutor(max_workers=max_workers) as exe:  
            futures = [exe.submit(worker, item) for item in targets_list]  

            for future in as_completed(futures):  
                try:  
                    processed += future.result()  
                except Exception:  
                    pass  

                progress.advance(task)  

    # =========================  
    # ===== OPTIONAL MOVE =====  
    # =========================  
    DC = '#00ffcc'  

    choice = Prompt.ask(  
        f'[bold {DC}] Procced? 𝚝𝚘 Move to Edited Foleder.[/] [dim](y/n)[/dim]',  
        default='y'  
    ).lower()  

    if choice == 'y':  
        edited_root = BASE_DIR / 'ZSDIC' / 'EDITED'  
        edited_root.mkdir(parents=True, exist_ok=True)  # ✅ FIX  

        moved = 0  # ✅ FIX  

        for f in Output_root.rglob('*'):  
            if f.is_file():  
                try:  
                    rel = f.relative_to(Output_root)  

                    edited_path = edited_root / rel  
                    edited_path.parent.mkdir(parents=True, exist_ok=True)  

                    f.replace(edited_path)  
                    moved += 1  

                except Exception:  
                    pass  

        final_path = edited_root  # ✅ FIX  
        console.print(f'[green]✔ Moved {moved} files to EDITED[/green]')  
    else:  
        console.print('[dim]Skipped moving to EDITED[/dim]')  
        final_path = Output_root  # ✅ FIX  

    # =========================  
    # ✅ RESULT  
    # =========================  
    console.print(Panel(f'''[bold green]✅ GRASS WHITE COMPLETE[/bold green]  

Files processed: {processed}  
Source: INPUT first → UNPACKED fallback  
Structure: Non Chunk  
Mode: Non-Chunk  
Output: {final_path}''', border_style='green'))  

    Prompt.ask('Press Enter to continue', default='')  
    return None

#=================== NO GRASS BASE PART 1 ==================
# =========================
# 🔥 OPTIONAL HEX PATCH SYSTEM
# =========================
from pathlib import Path

HEX_PATTERNS = {
    b'\xed\xff\xff\xff': b'',
    b'\xcd\xff\xff\xff': b''
}

TARGET_FILE = 'Master_Baltic_Landscape.uexp'


def apply_hex_patch(file_path: Path):
    try:
        data = file_path.read_bytes()

        for old, new in HEX_PATTERNS.items():
            data = data.replace(old, new)

        file_path.write_bytes(data)
        return True
    except Exception:
        return False


def auto_master_baltic_landscape_hex():
    unpacked_root = BASE_DIR/'OD_PAK'/'UNPACKED'
    edited_root = BASE_DIR/'OD_PAK'/'EDITED'
    edited_root.mkdir(parents=True, exist_ok=True)

    TARGET_FILE = 'Master_Baltic_Landscape.uexp'

    HEX_REPLACE = {
        b'\xed\xff\xff\xff': b'\x00\x00\x00\x00',
        b'\xcd\xff\xff\xff': b'\x00\x00\x00\x00'
    }

    console.print(Panel(
        '[bold cyan]🧩 MASTER BALTIC LANDSCAPE PATCH[/bold cyan]\n'
        'Hex replace EDFFFFFF / CDFFFFFF → 00000000',
        border_style='cyan'
    ))

    source_file = None
    source_root = None
    from_edited = False

    # ===== FIND SOURCE =====
    for f in edited_root.rglob(TARGET_FILE):
        source_file = f
        source_root = edited_root
        from_edited = True
        console.print('[yellow]ℹ Using EDITED file[/yellow]')
        break

    if not source_file:
        for f in unpacked_root.rglob(TARGET_FILE):
            source_file = f
            source_root = unpacked_root
            console.print('[cyan]ℹ Using UNPACKED file[/cyan]')
            break

    if not source_file:
        console.print('[red]❌ Master_Baltic_Landscape.uexp not found[/red]')
        time.sleep(1.2)
        return None

    # ===== READ =====
    try:
        data = source_file.read_bytes()
    except Exception as e:
        console.print(f"[red]❌ Read error:[/] {e}")
        time.sleep(1.2)
        return None

    # ===== CHECK ALREADY PATCHED =====
    already_done = all(pat not in data for pat in HEX_REPLACE)

    if from_edited and already_done:
        console.print(Panel(
            '[bold yellow]⚠ ALREADY PATCHED[/bold yellow]\nHex values already NULL.',
            border_style='yellow'
        ))
        Prompt.ask('[cyan]Press Enter To Continue[/cyan]', default='')
        return None

    # ===== PATCH =====
    modified = False

    for old, new in HEX_REPLACE.items():
        if old in data:
            data = data.replace(old, new)
            modified = True

    if not modified:
        console.print('[yellow]⚠ No Matching Hex Patterns Found[/yellow]')
        Prompt.ask('[cyan]Press Enter To Continue[/cyan]', default='')
        return None

    # ===== SAVE =====
    if source_root == unpacked_root:
        rel = source_file.relative_to(unpacked_root)
        parts = rel.parts
        relative_path = parts[1:] if len(parts) > 1 else parts
    else:
        relative_path = source_file.relative_to(edited_root)

    out_path = edited_root / Path(*relative_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_bytes(data)

    # ===== OPTIONAL MOVE =====
    DC = '#00ffcc'

    choice = Prompt.ask(
        f'[bold {DC}] Procced? 𝚝𝚘 Move to Edited Foleder.[/] [dim](y/n)[/dim]',
        default='y'
    ).lower()

    if choice == 'y':
        # file is already saved in EDITED
        moved = 1
        final_path = out_path

        console.print(f'[green]✔ File ready in EDITED → {out_path}[/green]')
    else:
        final_path = out_path
        console.print('[dim]Skipped moving to EDITED[/dim]')

    # ===== RESULT =====
    console.print(Panel(f'''[bold green]✅ PATCH SUCCESSFUL[/bold green]

File: {TARGET_FILE}
Source: {'EDITED' if from_edited else 'UNPACKED (pak root skipped)'}
Hex: EDFFFFFF / CDFFFFFF → 00000000
Structure: Non Chunk
Output: {final_path}''', border_style='green'))

    Prompt.ask('[cyan]Press Enter to continue[/cyan]', default='')
    return None
    
def handle_NoGrass_tool():
    while True:
        clear_screen()
        show_banner()

        console.print(Panel('[cyan]Select No_Grass_Mode[/cyan]', title='Patching Menu', border_style='cyan'))

        table = Table(box=box.SIMPLE)
        table.add_column('Option', justify='center')
        table.add_column('Mode')
        table.add_row('1', ' Zsdic No Grass ( Uasset )')
        table.add_row('2', ' Od Paks No Grass ( Uexp )')
        console.print(table)

        try:
            choice = Prompt.ask(
                '[bold yellow]Select option[/bold yellow]',
                choices=['1', '2', '0'],
                default='0',
                console=console
            )
        except KeyboardInterrupt:
            return None

        if choice == '1':
            auto_grass_white_smart()
        elif choice == '2':
            auto_master_baltic_landscape_hex()
        elif choice == '0':
            return None
 #=============== MAGIC BULLET EDITOR ==============
import struct
import os
from pathlib import Path
from rich.progress import Progress, SpinnerColumn, BarColumn, TextColumn
from rich.panel import Panel

# ================= TARGET =================

BOXES = {
    "Box16": [35.0, 33.0, 69.5],
    "Box17": [23.0, 25.0, 30.5],
    "Box21": [15.0, 30.0, 45.0],
    "Box22": [15.0, 30.0, 45.0],
    "Box24": [40.0, 33.0, 69.5],
}

MAX_GAP = 64

# ================= HELPERS =================

def f2b(f):
    return struct.pack("<f", f)

def b2f(b):
    return struct.unpack("<f", b)[0]

def find_all(data, pattern):
    pos = []
    start = 0
    while True:
        i = data.find(pattern, start)
        if i == -1:
            break
        pos.append(i)
        start = i + 1
    return pos

def find_loose_sequence(data, seq):
    results = []

    first_positions = find_all(data, f2b(seq[0]))

    for p0 in first_positions:
        p1_candidates = find_all(data[p0:p0+MAX_GAP], f2b(seq[1]))
        for p1_rel in p1_candidates:
            p1 = p0 + p1_rel

            p2_candidates = find_all(data[p1:p1+MAX_GAP], f2b(seq[2]))
            for p2_rel in p2_candidates:
                p2 = p1 + p2_rel

                results.append((p0, p1, p2))

    return results

# ================= MAIN =================

TARGET_FILE = 'CH_Base_SK_PhysicsAsset.uexp'

def Magic_Multiplier():
    input_root = BASE_DIR / 'AUTOCONFIGRATION' / 'MAGIC_BULLET' / 'INPUT'
    unpacked_root = BASE_DIR/'MINI_OBB'/'UNPACKED'
    Output_root = BASE_DIR / 'AUTOCONFIGRATION' / 'MAGIC_BULLET' / 'OUTPUT'

    Output_root.mkdir(parents=True, exist_ok=True)

    console.print(Panel(
        '[bold cyan]🎯 MAGIC MULTIPLIER[/bold cyan]\nSmart float sequence scaling Range 2-99',
        border_style='cyan'
    ))

    # ✅ SAFE INPUT
    try:
        multiplier = float(Prompt.ask('[cyan]Enter multiplier value[/cyan]', default='2.0'))
    except:
        console.print('[red]❌ Invalid multiplier[/red]')
        time.sleep(1.9)
        return None

    # =========================
    # 🔍 FIND TARGET FILES ONLY
    # =========================
    input_files = [f for f in input_root.rglob(TARGET_FILE) if f.is_file()]
    unpacked_files = [f for f in unpacked_root.rglob(TARGET_FILE) if f.is_file()]

    if input_files:
        files = input_files
        source_root = input_root
        console.print('[yellow]ℹ Using INPUT file[/yellow]')
    elif unpacked_files:
        files = unpacked_files
        source_root = unpacked_root
        console.print('[cyan]ℹ Using UNPACKED file[/cyan]')
    else:
        console.print(f'[red]❌ {TARGET_FILE} not found[/red]')
        console.print('[yellow]⚠ Place file in INPUT or unpack first[/yellow]')
        time.sleep(1.2)
        return None

    # =========================
    # ⚡ PROCESS
    # =========================
    total_patched = 0

    with Progress(
        SpinnerColumn(),
        TextColumn('[progress.description]{task.description}'),
        BarColumn(),
        console=console
    ) as progress:

        task = progress.add_task('[green]Processing target file...', total=len(files))

        for file in files:
            try:
                data = bytearray(file.read_bytes())
                original_size = len(data)
                patched = 0

                for name, seq in BOXES.items():
                    matches = find_loose_sequence(data, seq)

                    for (p0, p1, p2) in matches:
                        for pos in [p0, p1, p2]:
                            old = b2f(data[pos:pos+4])
                            new = old * multiplier
                            data[pos:pos+4] = f2b(new)
                            patched += 1

                if patched > 0:
                    if source_root == unpacked_root:
                        rel = file.relative_to(unpacked_root)
                        parts = rel.parts
                        relative_path = parts[1:] if len(parts) > 1 else parts
                        relative_path = Path(*relative_path)
                    else:
                        relative_path = file.relative_to(input_root)

                    out_path = Output_root / relative_path
                    out_path.parent.mkdir(parents=True, exist_ok=True)

                    if len(data) != original_size:
                        data = data[:original_size]

                    out_path.write_bytes(data)
                    total_patched += patched

            except Exception:
                pass

            progress.advance(task)

    # =========================
    # ===== OPTIONAL MOVE =====
    # =========================
    DC = '#00ffcc'

    choice = Prompt.ask(
        f'[bold {DC}] Procced? 𝚝𝚘 Move to Edited Foleder.[/] [dim](y/n)[/dim]',
        default='y'
    ).lower()

    if choice == 'y':
        edited_root = BASE_DIR / 'MINI_OBB' / 'EDITED'
        edited_root.mkdir(parents=True, exist_ok=True)

        moved = 0

        for f in Output_root.rglob('*'):
            if f.is_file():
                try:
                    rel = f.relative_to(Output_root)
                    edited_path = edited_root / rel
                    edited_path.parent.mkdir(parents=True, exist_ok=True)

                    f.replace(edited_path)
                    moved += 1

                except Exception:
                    pass

        final_path = edited_root
        console.print(f'[green]✔ Moved {moved} files to EDITED[/green]')
    else:
        console.print('[dim]Skipped moving to EDITED[/dim]')
        final_path = Output_root

    # =========================
    # ✅ RESULT
    # =========================
    console.print(Panel(f'''[bold green]✅ MAGIC MULTIPLIER COMPLETE[/bold green]

Target File: {TARGET_FILE}
Total Values Patched: {total_patched}
Multiplier Used: {multiplier}
Source: INPUT → UNPACKED fallback
Structure: Non Chunk
Output: {final_path}''', border_style='green'))

    Prompt.ask('Press Enter to continue', default='')

#================== PRO AIMBOT ===========
def auto_aimbot_uexp_smart():
    input_root = BASE_DIR / 'AUTOCONFIGRATION' / 'AIMBOT' / 'INPUT'
    unpacked_root = BASE_DIR / 'MINI_OBB' / 'UNPACKED'
    Output_root = BASE_DIR / 'AUTOCONFIGRATION' / 'AIMBOT' / 'OUTPUT'

    Output_root.mkdir(parents=True, exist_ok=True)

    TARGET_FILE = 'BP_ShootWeaponBase.uexp'

    console.print(Panel(
        '[bold cyan]🎯 AIMBOT AUTO PATCH[/bold cyan]\nSmart float modifier',
        border_style='cyan'
    ))

    # =========================
    # 🔍 FIND FILE
    # =========================
    source_file = None
    source_root = None
    from_input = False

    for f in input_root.rglob(TARGET_FILE):
        source_file = f
        source_root = input_root
        from_input = True
        console.print('[yellow]ℹ Using INPUT file[/yellow]')
        break

    if not source_file:
        for f in unpacked_root.rglob(TARGET_FILE):
            source_file = f
            source_root = unpacked_root
            console.print('[cyan]ℹ Using UNPACKED file[/cyan]')
            break

    if not source_file:
        console.print('[red]❌ {TARGET_FILE} not found[/red]')
        console.print('[yellow]⚠ Put file in INPUT or unpack first[/yellow]')
        time.sleep(1.2)
        return None

    # =========================
    # 🎯 DEFAULTS
    # =========================
    AIMBOT_DEFAULTS = [
        ("Range Rate",        8000.0),
        ("Speed Rate",         300.0),
        ("Range Rate Sight",  6000.0),
        ("Speed Rate Sight",   250.0),
        ("Crouch Rate",        200.0),
        ("Prone Rate",         150.0),
    ]

    def f2b(f): return struct.pack('<f', f)

    # =========================
    # 🧠 INPUT VALUES
    # =========================
    console.print('[bold yellow]Enter new values (blank = skip)[/bold yellow]\n')

    values = {}
    for label, default in AIMBOT_DEFAULTS:
        val = Prompt.ask(f"[cyan]{label}[/cyan] (default {default})", default="")
        if val.strip() == "":
            values[label] = None
        else:
            try:
                values[label] = float(val)
            except:
                values[label] = None

    # =========================
    # 📥 READ
    # =========================
    try:
        data = bytearray(source_file.read_bytes())
    except Exception as e:
        console.print(f"[red]❌ Read error:[/] {e}")
        time.sleep(1.2)
        return None

    # =========================
    # 🧠 DETECT ALREADY PATCHED
    # =========================
    already_done = True

    for label, default in AIMBOT_DEFAULTS:
        if values.get(label) is None:
            continue

        if f2b(default) in data:
            already_done = False
            break

    if already_done:
        console.print(Panel(
            '[bold yellow]⚠ ALREADY PATCHED[/bold yellow]\nNo default values found.',
            border_style='yellow'
        ))
        Prompt.ask('Press Enter to continue', default='')
        return None

    # =========================
    # ⚡ PATCH
    # =========================
    patched = 0

    from rich.progress import Progress, SpinnerColumn, BarColumn, TextColumn

    with Progress(
        SpinnerColumn(),
        TextColumn('[progress.description]{task.description}'),
        BarColumn(),
        console=console
    ) as progress:

        task = progress.add_task('[green]Patching values...', total=len(AIMBOT_DEFAULTS))

        for label, default in AIMBOT_DEFAULTS:
            new_val = values[label]

            if new_val is None:
                progress.advance(task)
                continue

            old = f2b(default)
            new = f2b(new_val)

            idx = data.find(old)

            if idx != -1:
                data[idx:idx+4] = new
                patched += 1

            progress.advance(task)

    if patched == 0:
        console.print('[yellow]⚠ No matching values found[/yellow]')
        return None

    # =========================
    # 💾 SAVE
    # =========================
    try:
        rel = source_file.relative_to(source_root)
    except:
        rel = source_file.name

    out_path = Output_root / rel
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_bytes(data)

    # =========================
    # 📦 MOVE OPTION
    # =========================
    DC = '#00ffcc'

    choice = Prompt.ask(
        f'[bold {DC}] Procced? 𝚝𝚘 Move to Edited Folder.[/] [dim](y/n)[/dim]',
        default='y'
    ).lower()

    if choice == 'y':
        edited_root = BASE_DIR / 'MINI_OBB' / 'EDITED'
        edited_root.mkdir(parents=True, exist_ok=True)

        edited_path = edited_root / rel
        edited_path.parent.mkdir(parents=True, exist_ok=True)

        out_path.replace(edited_path)
        final_path = edited_path

        console.print(f'[green]✔ Moved to EDITED → {edited_path}[/green]')
    else:
        final_path = out_path
        console.print('[dim]Skipped moving to EDITED[/dim]')

    # =========================
    # ✅ RESULT
    # =========================
    console.print(Panel(f'''[bold green]✅ AIMBOT PATCH COMPLETE[/bold green]

Patched Values: {patched}
Source: {"INPUT" if from_input else "UNPACKED"}
Mode: Float Replace
Output: {final_path}''', border_style='green'))

    Prompt.ask('Press Enter to continue', default='')
#=================== OBB ALL FUNCTION ==================

def show_type_menu(folder_type: str,type_name: str):
  '''Show menu for a specific type (ZSDIC, MINI_OBB, etc.)'''
  while True:
    clear_screen()
    show_banner()
    MENU_COLOR = '#66ff99'
    DESC_COLOR = '#ffcc66'
    TITLE_COLOR = '#00bfff'
    menu_panel = Panel(f'''[bold red]Use Ctrl+c To Stop Unpack Process..[/bold red]

[bold {MENU_COLOR}][1][/bold {MENU_COLOR}] UNPACK PAK            [bold {DESC_COLOR}]➛ Unpack PAK files[/bold {DESC_COLOR}]
[bold {MENU_COLOR}][2][/bold {MENU_COLOR}] REPACK MENU           [bold {DESC_COLOR}]➛ Repack PAK files[/bold {DESC_COLOR}]
[bold {MENU_COLOR}][3][/bold {MENU_COLOR}] COMPARE & DUMP        [bold {DESC_COLOR}]➛ Compare & dump PAK[/bold {DESC_COLOR}]
[bold {MENU_COLOR}][4][/bold {MENU_COLOR}] SEARCH TEXT           [bold {DESC_COLOR}]➛ Search text in files[/bold {DESC_COLOR}]
[bold {MENU_COLOR}][5][/bold {MENU_COLOR}] SEARCH FILES          [bold {DESC_COLOR}]➛ Search files by name[/bold {DESC_COLOR}]
[bold {MENU_COLOR}][6][/bold {MENU_COLOR}] CLEAR DATA            [bold {DESC_COLOR}]➛ Clear unpacked data[/bold {DESC_COLOR}]
[bold {MENU_COLOR}][7][/bold {MENU_COLOR}] UNPACK SINGLE BLOCK  [bold {DESC_COLOR}]➛ Targeted extract[/bold {DESC_COLOR}]
[bold {MENU_COLOR}][8][/bold {MENU_COLOR}] CREATE STRUCTURE      [bold {DESC_COLOR}]➛ Create folder structure[/bold {DESC_COLOR}]

[bold red][0][/bold red] BACK TO MAIN MENU''',border_style='cyan',padding=(1,3))
    console.print(menu_panel)
    try:
      choice = Prompt.ask('[bold yellow]Select option[/bold yellow]',choices=['1','2','3','4','5','6','7','8','0'],default='0')
    except KeyboardInterrupt:
      return None

    if choice == '1':
      handle_unpack(folder_type,type_name)
    else:
      if choice == '2':
        repack_menu(folder_type,type_name)
      else:
        if choice == '3':
          compare_dat_menu(folder_type)
        else:
          if choice == '4':
            search_text_in_files(folder_type,type_name)
          else:
            if choice == '5':
              search_files_by_name(folder_type, type_name)
            else:
              if choice == '6':
                handle_clear_data(folder_type,type_name)
              else:
                if choice == '7':
                  unpack_file_blocks_using_filename(folder_type)
                else:
                  if choice == '8':
                    create_folder_structure_with_filename(folder_type)
                  else:
                    if choice == '0':
                      return None
                    else:
                      continue
#=================== REPACK MENU ==================

def repack_menu(folder_type: str, type_name: str):
    console.print(Panel('[cyan]Select Repack Mode[/cyan]', title='Repack Menu', border_style='cyan'))
    table = Table(box=box.SIMPLE)
    table.add_column('Option', justify='center')
    table.add_column('Mode')
    table.add_row('1', '🔁 Non Chunk Repack ( Recommended )')
    table.add_row('2', '🧩 Chunk Repack')
    table.add_row('3', '💛 Non Chunk + Chunk')
    console.print(table)

    choice = Prompt.ask('[bold yellow]Select option[/bold yellow] ', default='0')

    if choice == '1':
        handle_repack(folder_type, type_name)
        
        return None

    elif choice == '2':
        pak_file = select_pak_file(folder_type, f'''Chunk Repack {type_name}''')
        if not pak_file:                     # Fixed: only proceed if a file was selected
            return None

        pak_file = Path(pak_file)
        edited_folder = BASE_DIR / folder_type / 'EDITED'
        if not edited_folder.exists() or not any(edited_folder.rglob('*')):   # Fixed: show error if empty/missing
            console.print(Panel('[red]❌ EDITED folder empty or missing[/red]', title='Error', border_style='red'))
            time.sleep(1.9)
            return None

        console.print(Panel(f'''[bold cyan]⚙ CHUNK REPACK PIPELINE[/bold cyan]\n[white]PAK:[/] [yellow]{pak_file.name}[/yellow]''',
                            border_style='cyan', padding=(0, 2)))

        console.print('\n[bold cyan]━━━ STEP 1/3 : AUTO CHUNK SPLIT CHECK ━━━[/bold cyan]')
        auto_split_big_chunks_for_repack(edited_folder)

        console.print('\n[bold cyan]━━━ STEP 2/3 : COPYING BASE PAK ━━━[/bold cyan]')
        output_pak = BASE_DIR / folder_type / 'REPACKED' / f'''{pak_file.stem}.pak'''
        output_pak.parent.mkdir(parents=True, exist_ok=True)      # Fixed: added parents=True
        try:
            shutil.copy2(pak_file, output_pak)
            console.print(f'''[green]✔ Base PAK copied:[/] [cyan]{output_pak.name}[/cyan]''')
        except Exception as e:
            console.print(Panel(f'''[red]❌ Copy failed: {e}[/red]''', title='Error', border_style='red'))
            time.sleep(1.9)
            return None

        console.print('\n[bold cyan]━━━ STEP 3/3 : CHUNK REPACKING ━━━[/bold cyan]')
        try:
            is_od_pack = folder_type == 'OD_PAK'
            pak_instance = TencentPakFile(pak_file, is_od=is_od_pack)
            chunk_repack_extracted(pak_instance, edited_folder, output_pak)
            console.print(Panel(f'''[bold green]🎉 CHUNK REPACK COMPLETE![/bold green]\n[white]Output PAK :[/] [cyan]{output_pak.name}[/cyan]\n[white]Location   :[/] [dim]{output_pak.parent}[/dim]''',
                                title='✅ Success', border_style='green', padding=(1, 2)))
        except Exception as e:
            console.print(Panel(f'''[red]❌ Chunk Repack failed[/red]\n{e}''', title='Error', border_style='red'))
           

        time.sleep(1.35)
        return None

    elif choice == '3':
        normal_then_chunk_repack(folder_type, type_name)
        return None

    else:
        return None
#======================== SPLIT & MERGE FILES FUNCTION ===================
from pathlib import Path
from rich.prompt import Prompt
from rich.panel import Panel
from math import ceil
from concurrent.futures import ThreadPoolExecutor


# -----------------------------
# SAFE CONSOLE INIT
# -----------------------------
try:
    console
except NameError:
    from rich.console import Console
    console = Console()


# -----------------------------
# CONFIG
# -----------------------------
CHUNK_SIZE = 64 * 1024  # 64KB
MAX_WORKERS = 4


# -----------------------------
# UE SAFE CHUNK NAME (FIXED)
# -----------------------------
def build_chunk_name(src_file: Path, part: int, total_chunks: int):

    filename = src_file.name

    # detect UE extensions safely
    known_exts = [".uasset", ".uexp", ".ubulk", ".bin"]

    base_name = src_file.stem
    file_ext = src_file.suffix

    for ext in known_exts:
        if filename.endswith(ext):
            base_name = filename[:-len(ext)]
            file_ext = ext
            break

    # 🔥 FIX: ALWAYS MIN 2 DIGITS
    pad = max(2, len(str(total_chunks)))
    num = str(part).zfill(pad)

    return f"{base_name}{num}{file_ext}"


# -----------------------------
# THREAD WRITER
# -----------------------------
def write_chunk(task):
    path, data = task
    path.write_bytes(data)
    return path.name


# -----------------------------
# MAIN SPLIT FUNCTION
# -----------------------------
def split_file_ui(input_dir: Path, output_dir: Path):

    input_dir = Path(input_dir)
    output_dir = Path(output_dir)

    if not input_dir.exists():
        console.print("[red]❌ INPUT folder not found[/red]")
        time.sleep(1.2)
        return

    files = sorted([f for f in input_dir.iterdir() if f.is_file()])

    if not files:
        console.print("[red]❌ No files found[/red]")
        time.sleep(1.2)
        return

    console.print("\n[cyan]📥 INPUT FILES[/cyan]")
    for i, f in enumerate(files, 1):
        console.print(f"  [{i}] {f.name}")

    try:
        idx = int(Prompt.ask("Select File Number")) - 1
        src_file = files[idx]
    except:
        console.print("[red]❌ Invalid selection[/red]")
        time.sleep(1.9)
        return

    # -----------------------------
    # OUTPUT FOLDER
    # -----------------------------
    out_dir = output_dir / src_file.stem
    out_dir.mkdir(parents=True, exist_ok=True)

    file_size = src_file.stat().st_size
    total_chunks = ceil(file_size / CHUNK_SIZE)

    console.print(f"\n[yellow]⚡ Splitting:[/] {src_file.name}")
    console.print(f"[cyan]Chunks:[/] {total_chunks}")
    console.print(f"[cyan]Threads:[/] {MAX_WORKERS}")

    tasks = []

    # -----------------------------
    # READ FILE
    # -----------------------------
    with open(src_file, "rb") as f:
        part = 1

        while True:
            chunk = f.read(CHUNK_SIZE)
            if not chunk:
                break

            chunk_name = build_chunk_name(src_file, part, total_chunks)
            out_path = out_dir / chunk_name

            tasks.append((out_path, chunk))
            part += 1

    # -----------------------------
    # MULTI-THREAD WRITE
    # -----------------------------
    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:
        list(executor.map(write_chunk, tasks))

    # -----------------------------
    # RESULT
    # -----------------------------
    console.print(Panel(
        f"""[bold green]✅ SPLIT COMPLETE[/bold green]
[white]File:[/] {src_file.name}
[white]Output:[/] {out_dir}
[white]Chunks:[/] {total_chunks}
[white]Threads:[/] {MAX_WORKERS}""",
        border_style="green"
    ))

    Prompt.ask("Press Enter...", default="")
#======== MERGER FUNCTIONS ==========#
from pathlib import Path
from collections import defaultdict
import re
import hashlib
import json
from rich.prompt import Prompt
from rich.panel import Panel
from rich.progress import Progress, SpinnerColumn, TextColumn, BarColumn, TaskProgressColumn, TimeElapsedColumn


# -----------------------------
# STORAGE SAFE (TERMUX)
# -----------------------------
def detect_storage_root():
    for p in [Path("/storage/emulated/0"), Path("/sdcard"), Path.home()]:
        if p.exists():
            return p
    return Path(".")


# -----------------------------
# SHA256 (OPTIONAL USE)
# -----------------------------
def sha256(file_path: Path):
    h = hashlib.sha256()
    with open(file_path, "rb") as f:
        while True:
            data = f.read(1024 * 1024)
            if not data:
                break
            h.update(data)
    return h.hexdigest()


# -----------------------------
# MAIN MERGE ENGINE
# -----------------------------
def merge_file_ui(merge_dir):

    base_dir = Path(merge_dir)

    input_dir = base_dir / "INPUT"
    output_dir = base_dir / "OUTPUT"

    output_dir.mkdir(parents=True, exist_ok=True)

    console.print(f"[cyan]📱 Storage:[/] {detect_storage_root()}")
    console.print(f"[cyan]📥 INPUT Path:[/] {input_dir}")

    if not input_dir.exists():
        console.print("[red]❌ INPUT folder not found[/red]")
        time.sleep(1.2)
        return

    # -----------------------------
    # COLLECT ALL FILES (NO FOLDERS REQUIRED)
    # -----------------------------
    files = [f for f in input_dir.iterdir() if f.is_file()]

    if not files:
        console.print("[red]❌ No files found in INPUT[/red]")
        time.sleep(1.2)
        return

    # -----------------------------
    # GROUP FILES BY BASE NAME
    # -----------------------------
    groups = defaultdict(list)

    for f in files:
        # extract base name (remove numbers + extensions)
        name = re.sub(r"\d+$", "", f.stem)
        name = name.replace(".uasset", "").replace(".uexp", "").replace(".ubulk", "")
        groups[name].append(f)

    # -----------------------------
    # PICK BIGGEST GROUP (MAIN ASSET SET)
    # -----------------------------
    src_group = max(groups.values(), key=lambda g: len(g))

    console.print(f"[green]📦 Detected chunk set:[/] {len(src_group)} files")

    # -----------------------------
    # SORT CHUNKS PROPERLY
    # -----------------------------
    def sort_key(f: Path):
        # extract number from filename (BP_PlayerPawn01)
        match = re.search(r"(\d+)", f.stem)
        return int(match.group(1)) if match else 0

    ordered = sorted(src_group, key=sort_key)

    # -----------------------------
    # OUTPUT FILE
    # -----------------------------
    out_file = output_dir / f"{ordered[0].stem}_merged.bin"

    console.print(f"\n[yellow]🔗 Merging →[/] {out_file}")

    total_size = sum(f.stat().st_size for f in ordered)
    corrupted = 0

    # -----------------------------
    # MERGE PROCESS
    # -----------------------------
    with Progress(
        SpinnerColumn(),
        TextColumn("[progress.description]{task.description}"),
        BarColumn(),
        TaskProgressColumn(),
        TimeElapsedColumn(),
        console=console,
        expand=True
    ) as prog:

        task = prog.add_task("[cyan]Merging chunks...", total=total_size)

        with open(out_file, "wb") as out:

            for f in ordered:
                try:
                    with open(f, "rb") as inp:
                        while True:
                            data = inp.read(1024 * 1024)
                            if not data:
                                break
                            out.write(data)
                            prog.update(task, advance=len(data))
                except:
                    console.print(f"[red]⚠ Skipped:[/] {f.name}")
                    corrupted += 1

    # -----------------------------
    # RESULT
    # -----------------------------
    console.print(Panel(
        f"""[bold green]✅ MERGE COMPLETE[/bold green]
[white]INPUT:[/] {input_dir}
[white]Files Merged:[/] {len(ordered)}
[red]Skipped:[/] {corrupted}
[cyan]OUTPUT:[/] {out_file}""",
        border_style="green"
    ))

    Prompt.ask("Press Enter...", default="")
#=================#
import mmap
import shutil
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor, as_completed
from collections import defaultdict
from rich.prompt import Prompt
from rich.progress import Progress, SpinnerColumn, TextColumn, BarColumn, TaskProgressColumn


# -----------------------------
# MAIN SEARCH ENGINE
# -----------------------------
def smart_search_engine(base_dir: Path):

    console.print('[bold cyan]🚀 SMART SEARCH ENGINE (AUTO MOVE RESULTS)[/bold cyan]')

    # -----------------------------
    # FOLDERS
    # -----------------------------
    input_dir = base_dir / "INPUT"
    output_dir = base_dir / "OUTPUT"
    result_dir = base_dir / "Search_Output"

    input_dir.mkdir(parents=True, exist_ok=True)
    output_dir.mkdir(parents=True, exist_ok=True)
    result_dir.mkdir(parents=True, exist_ok=True)

    # -----------------------------
    # SELECT OUTPUT FOLDER
    # -----------------------------
    folders = sorted([d for d in output_dir.iterdir() if d.is_dir()])

    if not folders:
        console.print('[red]❌ No OUTPUT folders found[/red]')
        time.sleep(1.2)
        return

    console.print('\n[cyan]📂 Select Folder[/cyan]')
    for i, d in enumerate(folders, 1):
        console.print(f'  [{i}] {d.name}')

    try:
        idx = int(Prompt.ask('Select')) - 1
        target_dir = folders[idx]
    except:
        console.print('[red]❌ Invalid selection[/red]')
        time.sleep(1.9)
        return

    # -----------------------------
    # SEARCH INPUT
    # -----------------------------
    query = Prompt.ask('\n[yellow]Enter TEXT to search[/yellow]').strip()

    if not query:
        console.print('[red]❌ Empty input[/red]')
        time.sleep(1.9)
        return

    search_bytes = query.encode(errors='ignore')

    # -----------------------------
    # FILES
    # -----------------------------
    files = sorted([f for f in target_dir.rglob("*") if f.is_file()])

    if not files:
        console.print('[red]❌ No files found[/red]')
        time.sleep(1.2)
        return

    found = []
    freq = defaultdict(int)

    # -----------------------------
    # SCAN FUNCTION
    # -----------------------------
    def scan_file(f: Path):
        try:
            with open(f, "rb") as fp:
                with mmap.mmap(fp.fileno(), 0, access=mmap.ACCESS_READ) as mm:
                    if mm.find(search_bytes) != -1:
                        return f
        except:
            return None

        return None

    # -----------------------------
    # SCAN
    # -----------------------------
    with Progress(
        SpinnerColumn(),
        TextColumn("[progress.description]{task.description}"),
        BarColumn(),
        TaskProgressColumn(),
        console=console,
        expand=True
    ) as prog:

        task = prog.add_task("[cyan]Scanning files...", total=len(files))

        with ThreadPoolExecutor(max_workers=8) as ex:
            futures = {ex.submit(scan_file, f): f for f in files}

            for fut in as_completed(futures):
                res = fut.result()

                if res:
                    found.append(res)
                    freq[res.name] += 1
                    prog.print(f"[green]✔ FOUND:[/] {res.name}")

                prog.advance(task)

    # -----------------------------
    # RESULTS
    # -----------------------------
    if not found:
        console.print("\n[red]❌ No matches found[/red]")
        time.sleep(1.9)
        return

    console.print(f"\n[bold green]✅ FOUND: {len(found)} file(s)[/bold green]")

    # -----------------------------
    # AUTO MOVE RESULTS
    # -----------------------------
    save_folder = result_dir / f"matches_{query.replace(' ', '_')}"
    save_folder.mkdir(parents=True, exist_ok=True)

    for f in found:
        try:
            shutil.copy(f, save_folder / f.name)
        except:
            pass

    console.print(f"[green]📁 Results saved to:[/] {save_folder}")
    Prompt.ask("\nPress Enter...", default="")

def file_split_merge_menu():
  '''
FILE SPLIT / MERGE MAIN MENU
Folder structure created inside WORKING DIR (SRCHUB)
'''
  split_merge_root = BASE_DIR / 'Split_Merge'
  split_dir = split_merge_root / 'Split'
  merge_dir = split_merge_root / 'Merge'

  split_dir.mkdir(parents=True, exist_ok=True)
  merge_dir.mkdir(parents=True, exist_ok=True)

  console.print(Panel(
    f'''[bold cyan]📂 File Split / Merge[/bold cyan]
[white]Working Dir:[/] {split_merge_root}''',
    border_style='cyan'
  ))

  table = Table(box=box.SIMPLE)
  table.add_column('Option', justify='center', style='bold cyan')
  table.add_column('Action', style='white')

  table.add_row('1', '✂️ Split File (1 MB chunks)')
  table.add_row('2', '🧩 Merge Chunks')
  table.add_row('3', '🔎 Search Text In Split Dir')
  table.add_row('0', '⬅ Back to Menu')

  console.print(table)

  choice = Prompt.ask(
    '[bold yellow]Select option[/bold yellow]',
    choices=['1', '2', '3', '0'],
    default='0'
  )

  if choice == '1':
    input_dir = split_dir / "INPUT"
    output_dir = split_dir / "OUTPUT"
    output_dir.mkdir(parents=True, exist_ok=True)

    split_file_ui(input_dir, output_dir)

  elif choice == '2':
    merge_file_ui(merge_dir)

  elif choice == '3':
    smart_search_engine(split_dir)

  return None

#============= CREATE STRUCTURE WITH FILENAME ==========

from concurrent.futures import ThreadPoolExecutor, as_completed
from rich.progress import Progress, SpinnerColumn, BarColumn, TextColumn
import os, fnmatch, time


def create_folder_structure_with_filename(folder_type: str):
    '''
    PRO VERSION:
    - Multi-thread search
    - Live progress bar
    - Wildcard support (*.uasset)
    - Fast + clean structure creation
    '''

    base_dir = BASE_DIR / folder_type
    unpacked_root = base_dir / 'UNPACKED'
    edited_root = base_dir / 'EDITED'

    filename = Prompt.ask('[yellow]Enter file name (* wildcard supported)[/yellow]').strip().lower()

    if not filename:
        console.print('[red]❌ No filename entered[/red]')
        time.sleep(1.9)
        return None

    pak_folders = [f for f in unpacked_root.iterdir() if f.is_dir()]

    if not pak_folders:
        console.print('[red]❌ No PAK folders found[/red]')
        time.sleep(1.2)
        return None

    # =========================
    # ⚙️ SETTINGS
    # =========================
    max_workers = min(6, os.cpu_count() or 4)

    found_paths = []
    processed = 0
    start_time = time.time()

    # =========================
    # 🔍 WORKER
    # =========================
    def search_in_folder(pak_folder):
        local_results = []
        scanned = 0

        try:
            for file_path in pak_folder.rglob('*'):
                if not file_path.is_file():
                    continue

                scanned += 1

                if fnmatch.fnmatch(file_path.name.lower(), filename):
                    local_results.append((pak_folder, file_path))

        except:
            pass

        return local_results, scanned

    # =========================
    # 🚀 MULTI-THREAD SEARCH + UI
    # =========================
    with Progress(
        SpinnerColumn(style="cyan"),
        TextColumn("[bold cyan]{task.description}"),
        BarColumn(),
        TextColumn("{task.percentage:>3.0f}%"),
        TextColumn("[yellow]{task.fields[speed]}[/yellow]"),
        console=console,
        refresh_per_second=20
    ) as progress:

        task = progress.add_task(
            "⠋ Scanning folders...",
            total=len(pak_folders),
            speed="0 files/s"
        )

        with ThreadPoolExecutor(max_workers=max_workers) as executor:
            futures = [executor.submit(search_in_folder, pf) for pf in pak_folders]

            for future in as_completed(futures):
                results, scanned = future.result()

                found_paths.extend(results)
                processed += scanned

                elapsed = time.time() - start_time
                speed = processed / elapsed if elapsed > 0 else 0

                progress.update(
                    task,
                    advance=1,
                    description=f"[cyan]⠋ Scanning... ({len(found_paths)} hits)[/cyan]",
                    speed=f"{speed:.1f} files/s"
                )

    # =========================
    # 📁 CREATE STRUCTURE
    # =========================
    if not found_paths:
        console.print(Panel(
            f'''[red]❌ File not found in UNPACKED[/red]\n{filename}''',
            title='Not Found',
            border_style='red'
        ))
    else:
        for pak_folder, file_path in found_paths:
            try:
                relative_path = file_path.relative_to(pak_folder)
                target_path = edited_root / relative_path.parent
                target_path.mkdir(parents=True, exist_ok=True)

                console.print(Panel(f'''[green]✅ Folder Structure Created[/green]

[cyan]File Found:[/] {file_path}
[cyan]EDITED Path:[/] {target_path}''',
                    title='Success',
                    border_style='green'
                ))

            except Exception as e:
                console.print(f"[red]❌ Error:[/] {e}")

    Prompt.ask('Press Enter...', default='')
    return None
#==================== AUTO_CONFIGURATION_MENU ======================
def auto_configuration_menu():
    while True:
        clear_screen()
        show_banner()
        MENU_COLOR = '#66ff99'
        DESC_COLOR = '#ffcc66'
        TITLE_COLOR = '#00bfff'
        menu_panel = Panel(f'''[bold {DESC_COLOR}]AUTO CONFIGURATION[/bold {DESC_COLOR}]

[bold {MENU_COLOR}][1][/bold {MENU_COLOR}] HEADSHOT MOD        [bold {DESC_COLOR}]➛ Auto+Manual[/bold {DESC_COLOR}]
[bold {MENU_COLOR}][2][/bold {MENU_COLOR}] WHITE BODY MOD      [bold {DESC_COLOR}]➛ Auto+Manual[/bold {DESC_COLOR}]
[bold {MENU_COLOR}][3][/bold {MENU_COLOR}] AUTO NO GRASS       [bold {DESC_COLOR}]➛ Uasset And Od_pakk[/bold {DESC_COLOR}]
[bold {MENU_COLOR}][4][/bold {MENU_COLOR}] ANTINA              [bold {DESC_COLOR}]➛ BP_PlayerPawn.uexp[/bold {DESC_COLOR}]

[bold {MENU_COLOR}][5][/bold {MENU_COLOR}] PRO AIMBOT          [bold {DESC_COLOR}]➛ Auto+Manual[/bold {DESC_COLOR}]
[bold {MENU_COLOR}][6][/bold {MENU_COLOR}] MAGIC BULLET        [bold {DESC_COLOR}]➛ Auto+Manual[/bold {DESC_COLOR}]
[bold {MENU_COLOR}][7][/bold {MENU_COLOR}] CREDIT EDITOR       [bold {DESC_COLOR}]➛ Uasset And Od_pakk[/bold {DESC_COLOR}]
[bold {MENU_COLOR}][8][/bold {MENU_COLOR}] FAST JIGGLE         [bold {DESC_COLOR}]➛ BP_PlayerPawn.uexp[/bold {DESC_COLOR}]

[bold {MENU_COLOR}][9][/bold {MENU_COLOR}] FAST PARACHUTE      [bold {DESC_COLOR}]➛ Auto+Manual[/bold {DESC_COLOR}]
[bold {MENU_COLOR}][10][/bold {MENU_COLOR}] FAST WEAPON-SWITCH  [bold {DESC_COLOR}]➛ Auto+Manual[/bold {DESC_COLOR}]
[bold {MENU_COLOR}][11][/bold {MENU_COLOR}] AUTO SNIPER         [bold {DESC_COLOR}]➛ Uasset And Od_pakk[/bold {DESC_COLOR}]
[bold {MENU_COLOR}][12][/bold {MENU_COLOR}] AUTO SHOTGUN        [bold {DESC_COLOR}]➛ BP_PlayerPawn.uexp[/bold {DESC_COLOR}]

[bold {MENU_COLOR}][13][/bold {MENU_COLOR}] NO RECOIL           [bold {DESC_COLOR}]➛ Auto+Manual[/bold {DESC_COLOR}]
[bold {MENU_COLOR}][14][/bold {MENU_COLOR}] NO SHAKE            [bold {DESC_COLOR}]➛ Auto+Manual[/bold {DESC_COLOR}]
[bold {MENU_COLOR}][15][/bold {MENU_COLOR}] SMALL SCOPE         [bold {DESC_COLOR}]➛ Uasset And Od_pakk[/bold {DESC_COLOR}]
[bold {MENU_COLOR}][16][/bold {MENU_COLOR}] I-PAD VEIW          [bold {DESC_COLOR}]➛ BP_PlayerPawn.uexp[/bold {DESC_COLOR}]

[bold {MENU_COLOR}][17][/bold {MENU_COLOR}] LONG JUMP           [bold {DESC_COLOR}]➛ Auto+Manual[/bold {DESC_COLOR}]
[bold {MENU_COLOR}][18][/bold {MENU_COLOR}] Y-EFFECT            [bold {DESC_COLOR}]➛ Uasset And Od_pakk[/bold {DESC_COLOR}]
[bold {MENU_COLOR}][19][/bold {MENU_COLOR}] CARS SPEED          [bold {DESC_COLOR}]➛ BP_PlayerPawn.uexp[/bold {DESC_COLOR}]
[bold red][0][/bold red] Back to Main Menu''', border_style='cyan', padding=(1, 3))
        console.print(menu_panel)

        choice = Prompt.ask('[bold yellow]Select option[/bold yellow] ', default='0')
        if choice == '1':
            handle_autoheadshot_tool()
        elif choice == '2':
            auto_white_body_smart()
        elif choice == '3':
            handle_NoGrass_tool()
        elif choice == '5':
            auto_aimbot_uexp_smart()
        elif choice == '6':
            Magic_Multiplier()
        elif choice == '0':
            return None
        else:
            continue
#==================ENCRYPTION & DECRYPTION FUNCTION===============
_MINI_BYTES = bytes.fromhex('a207970006046e500e000000486c42adac7abf083cb61f01f805e156acf00638733f82b80aeefb1fd6d98dedb47ad1a6')
_ZSDIC_BYTES = bytes.fromhex('76f6150006046e500e000000f4eeff5d2e38812ae810e2689c81eee55f3b20bc6337dcb80aeefb1fc15764d1b47ad1a6')
_TAIL_BYTES = bytes.fromhex('b47ad1a6')
def _ep_lp(p) -> str:
  s = str(p)
  if os.name != 'nt' or s.startswith('\\\\?\\'):
    return s
  else:
    s = os.path.abspath(s)
    if s.startswith('\\\\'):
      return '\\\\?\\UNC\\'+s[2:]
    else:
      return '\\\\?\\'+s

def _ep_open(p,mode='rb'):
  return open(_ep_lp(p),mode)

def _ep_paks(folder: Path) -> list:
  if not folder.exists():
    return []
  else:
    return sorted([f for f in folder.iterdir() if f.is_file() if f.suffix.lower() in ('.pak','.obb')],key=lambda x: x.name.lower())

def _ep_sz(p: Path) -> str:
  try:
    b = os.path.getsize(_ep_lp(p))
    if b >= 1073741824:
      return f'''{b/1073741824:.2f} GB'''
    else:
      if b >= 1048576:
        return f'''{b/1048576:.2f} MB'''
      else:
        return f'''{b/1024:.1f} KB'''

  except:
    return '?'

def _ep_rand_byte() -> int:
  import random
  return random.randint(0,255)

def _ep_encrypt_normal(src: Path,dst: Path) -> bool:
  try:
    shutil.copy2(_ep_lp(src),_ep_lp(dst))
    with _ep_open(dst,'r+b') as f:
      f.seek(0,2)
      size = f.tell()
      if size < 45:
        return False
      else:
        f.seek(max(0,size-45))
        f.write(b'\x00' * 45)
    return True
  except Exception as e:
    console.print(f'''  [red]✖[/red]  {src.name}: {e}''')
    return False

def _ep_build_v2_tail(enc_level: int,custom_key) -> bytes:
  remaining = 41-enc_level
  tail = bytearray()
  if remaining > 0:
    tail.append(103)

  if remaining > 1:
    tail.append(109)

  kb = list(custom_key.encode('utf-8')[:20]) if custom_key else []
  for i in range(2,remaining):
    ki = i-2
    tail.append(kb[ki] if ki < len(kb) else _ep_rand_byte())

  tail += _TAIL_BYTES
  return bytes(tail)

def _ep_encrypt_v2(src: Path,dst: Path,enc_level: int,custom_key) -> bool:
  try:
    with _ep_open(src,'rb') as f:
      data = f.read()

  except Exception as e:
    console.print(f'''  [red]✖[/red]  {src.name}: {e}''')
    return False

  if len(data) < 45:
    return False
  else:
    with open(_ep_lp(dst),'wb') as f:
      f.write(data[:-45]+_ep_build_v2_tail(enc_level,custom_key))

    return True

def _ep_decrypt(src: Path,dst: Path,sig: bytes) -> bool:
  try:
    shutil.copy2(_ep_lp(src),_ep_lp(dst))
    with _ep_open(dst,'r+b') as f:
      f.seek(0,2)
      size = f.tell()
      if size < 48:
        return False
      else:
        f.seek(size-48)
        f.write(sig)
    return True
  except Exception as e:
    console.print(f'''  [red]✖[/red]  {src.name}: {e}''')
    return False

def _ep_show_files(files: list,title: str):
  MC = '#66ff99'
  DC = '#ffcc66'
  TC = '#00bfff'
  stripe = [MC,'#4cc9f0','#f72585',DC]
  t = Table(box=box.SIMPLE,border_style='dim',expand=True)
  t.add_column('#',style=f'''bold {DC}''',width=4,justify='right')
  t.add_column('FILE NAME',style='bold white')
  t.add_column('SIZE',justify='right',style='dim')
  for i,f in enumerate(files,1):
    t.add_row(str(i),f'''[bold {stripe[i-1%4]}]{f.name}[/]''',_ep_sz(f))

  console.print(Panel(t,title=f'''[bold {TC}]{title}[/]''',border_style='cyan'))

def _ep_show_result(rows,title,ok,fail):
  MC = '#66ff99'
  TC = '#00bfff'
  t = Table(box=box.SIMPLE,border_style='dim',expand=True)
  t.add_column('',width=3,justify='center')
  t.add_column('FILE',style='white')
  t.add_column('STATUS',justify='center')
  for icon,name,markup in rows:
    c = MC if icon == '✔' else 'red'
    t.add_row(f'''[bold {c}]{icon}[/]''',name,markup)

  if fail:
    pass

  console.print(Panel(t, title=f'''[bold {TC}]{title}[/]''', border_style='yellow'))
  if fail:
    pass

def _ep_op_normal_enc():
  MC = '#66ff99'
  DC = '#ffcc66'
  TC = '#00bfff'
  in_dir = BASE_DIR/'ENC_DEC'/'NORMAL_ENC'/'INPUT'
  out_dir = BASE_DIR/'ENC_DEC'/'NORMAL_ENC'/'OUTPUT'
  clear_screen()
  show_banner()
  console.print(Panel(f'''[bold {TC}]NORMAL ENCRYPTION[/bold {TC}]\n[{TC}]'''+'──────────────────────────────'+f'''[/]

[{MC}]Input  :[/] [white]{in_dir}[/white]\n[{MC}]Output :[/] [white]{out_dir}[/white]

[dim]Encrypt OBB with Best Encryption[/dim]''',border_style='cyan',padding=(1,3)))
  files = _ep_paks(in_dir)
  if not files:
    console.print(Panel(f'''[red]⚠  No .pak / .obb files found![/red]
[white]Place files here:
[cyan]{in_dir}[/cyan][/white]''',title='❗ No Files',border_style='red'))
    Prompt.ask('\n[white]Press Enter to return...[/white]',default='')
    return None
  else:
    _ep_show_files(files,f'''📥 INPUT  —  {len(files)} file(s)''')
    console.print()
    yn = Prompt.ask(f'''[bold {DC}]Proceed? {len(files)} file(s) will be encrypted[/] [dim](y/n)[/dim]''',default='y')
    if yn.strip().lower() != 'y':
      console.print('[dim]  Cancelled.[/dim]')
      return None
    else:
      console.print()
      rows = []
      fail = 0
      ok = 0
      with Progress(SpinnerColumn(spinner_name='dots2'),TextColumn(f'''[bold {MC}]{{task.description}}'''),BarColumn(bar_width=None),TaskProgressColumn(),TimeElapsedColumn(),console=console) as prog:
        task = prog.add_task('Encrypting (Normal)...',total=len(files))
        for f in files:
          if _ep_encrypt_normal(f,out_dir/f.name):
            ok += 1
            rows.append(('✔',f.name,f'''[bold {MC}]ENCRYPTED ✔[/]'''))
          else:
            fail += 1
            rows.append(('✖',f.name,'[bold red]FAILED ✖[/]'))

          prog.advance(task)

      console.print()
      _ep_show_result(rows,'📊 NORMAL ENCRYPT RESULT',ok,fail)
      console.print(f'''  [dim]Output:[/]  [cyan]{out_dir}[/cyan]\n''')
      Prompt.ask('\n[white]Press Enter to return to menu...[/white]',default='')
      return None

def _ep_op_custom_enc():
    GOLD = '#ffd60a'
    TEAL = '#00f5d4'
    PINK = '#f72585'
    SKY = '#4cc9f0'
    PURPLE = '#7209b7'
    DIM = 'grey37'

    in_dir = BASE_DIR/'ENC_DEC'/'CUSTOM_ENC'/'INPUT'
    out_dir = BASE_DIR/'ENC_DEC'/'CUSTOM_ENC'/'OUTPUT'

    clear_screen()
    show_banner()

    files = _ep_paks(in_dir)

    if not files:
        console.print(Panel(f'''[bold red]  No .pak / .obb files found in INPUT folder.[/bold red]

  [white]Place your files here:[/white]
  [bold {TEAL}]{in_dir}[/bold {TEAL}]''',
        title='[bold red]  ✖  No Files  [/]',
        border_style='red',
        box=box.ROUNDED,
        padding=(0,2)))
        Prompt.ask(f'''\n[{DIM}]Press Enter to go back...[/{DIM}]''', default='')
        return None

    # ================= HEADER =================
    info_grid = Table.grid(expand=True, padding=(0,2))
    info_grid.add_column(ratio=1)
    info_grid.add_column(ratio=1)
    info_grid.add_row(
        f'''[bold {TEAL}]📥  INPUT[/]  [dim]{in_dir}[/dim]''',
        f'''[bold {GOLD}]📤  OUTPUT[/]  [dim]{out_dir}[/dim]'''
    )

    console.print(Panel(info_grid,
        title=f'''[bold black on {GOLD}]  ◈  CUSTOM ENCRYPTION  V2  ◈  [/]''',
        border_style=GOLD,
        box=box.HEAVY_HEAD,
        padding=(0,1)))

    console.print()

    console.print(Panel(f'''[bold {GOLD}]  ⚠   IMPORTANT[/bold {GOLD}]

  [white]Backup your [bold {PINK}]ORIGINAL & MODIFIED PAK[/bold {PINK}] before proceeding.[/white]
  [white]Custom encrypted files [bold red]CANNOT be decrypted[/bold red] back to original.[/white]''',
        border_style=PINK,
        box=box.ROUNDED,
        padding=(0,2)))

    console.print()

    confirm = Prompt.ask(f'''[bold {GOLD}]  Understood — continue?[/bold {GOLD}] [dim](y/n)[/dim]''')
    if confirm.strip().lower() != 'y':
        console.print(f'''\n  [{DIM}]Cancelled.[/]''')
        return None

    # ================= STEP 1 =================
    console.print()
    console.print(Rule(f'''[bold {TEAL}]  STEP 1 of 2  —  Encryption Level  [/]''', style=PURPLE))
    console.print()

    level_desc = {
        1:'Lightest — minimal tail removal',
        2:'Very light',
        3:'Light',
        4:'Moderate',
        5:'Medium — balanced',
        6:'Strong',
        7:'Very strong',
        8:'Heavy',
        9:'Very heavy',
        10:'Maximum — deepest tail removal'
    }

    lvl_table = Table(box=box.SIMPLE, border_style=DIM, expand=True, show_header=False)
    lvl_table.add_column('LVL', style=f'''bold {GOLD}''', width=5, justify='center')
    lvl_table.add_column('BAR', width=14)
    lvl_table.add_column('DESC', style=DIM)

    for n in range(1,11):
        filled = '█'*n + '░'*(10-n)
        col = TEAL if n <= 3 else GOLD if n <= 6 else PINK if n <= 9 else 'red'
        lvl_table.add_row(str(n), f'''[{col}]{filled}[/{col}]''', level_desc[n])

    console.print(Panel(lvl_table,
        title=f'''[bold {TEAL}]  Encryption Strength  [/]''',
        border_style=TEAL,
        box=box.ROUNDED))

    console.print()

    # LEVEL INPUT
    while True:
        raw = Prompt.ask(f'''[bold {TEAL}]  Enter level[/bold {TEAL}] [dim][1–10][/dim]''').strip()
        if raw.isdigit():
            enc_level = int(raw)
            if 1 <= enc_level <= 10:
                break
        console.print(f'''[red]❌ Invalid level. Please enter 1-10.[/red]''')
        time.sleep(1.9)

    bar_filled = '█'*enc_level + '░'*(10-enc_level)
    bar_col = TEAL if enc_level <= 3 else GOLD if enc_level <= 6 else PINK

    console.print(f'''\n  [bold {bar_col}]{bar_filled}[/]  [bold {GOLD}]Level {enc_level}[/]  [dim]— {level_desc[enc_level]}[/dim]\n''')

    # ================= STEP 2 =================
    console.print(Rule(f'''[bold {SKY}]  STEP 2 of 2  —  Encryption Key  [/]''', style=PURPLE))
    console.print()

    console.print('''  [dim]A custom key embeds your signature into the encrypted PAK tail.[/dim]
  [dim]Skip to use random bytes instead.[/dim]
''')

    custom_key = None

    use_key = Prompt.ask(f'''[bold {SKY}]  Add a custom key?[/bold {SKY}] [dim](y/n)[/dim]''', default='n').strip().lower()

    if use_key == 'y':
        while True:
            ki = Prompt.ask(f'''[bold {PINK}]  Enter key[/bold {PINK}] [dim](max 20 characters)[/dim]''').strip()

            if not ki:
                console.print('  [red]Key cannot be empty.[/red]')
                continue

            if len(ki) > 20:
                over = len(ki) - 20
                console.print(f'''  [bold red]✖[/bold red]  [red]{len(ki)} characters — {over} over limit.[/red]''')
                continue

            custom_key = ki
            used_bar = '▮'*len(ki) + '▯'*(20-len(ki))

            console.print(f'''\n  [bold {TEAL}]✔  Key set[/bold {TEAL}]
  [bold {GOLD}]{custom_key}[/bold {GOLD}]
  [{TEAL}]{used_bar}[/{TEAL}]  [dim]{len(ki)}/20 chars[/dim]\n''')
            break
    else:
        console.print('''  [dim]Skipped — tail will use random bytes.[/dim]\n''')

    # ================= SUMMARY =================
    bar_final = f'''[{bar_col}]{'█'*enc_level}{'░'*(10-enc_level)}[/{bar_col}]'''

    summary_grid = Table.grid(expand=True, padding=(0,3))
    summary_grid.add_column(ratio=1)
    summary_grid.add_column(ratio=1)

    summary_grid.add_row(f'''[bold {GOLD}]LEVEL[/]''', f'''[bold {bar_col}]{enc_level}[/]  {bar_final}''')
    summary_grid.add_row(f'''[bold {GOLD}]KEY[/]''',
                         f'''[bold {SKY}]{custom_key}[/]''' if custom_key else f'''[{DIM}]None — random bytes[/{DIM}]''')
    summary_grid.add_row(f'''[bold {GOLD}]STRENGTH[/]''', f'''[{bar_col}]{level_desc[enc_level]}[/{bar_col}]''')

    console.print(Panel(summary_grid,
        title=f'''[bold black on {GOLD}]  ◈  ENCRYPTION CONFIG  ◈  [/]''',
        border_style=GOLD,
        box=box.HEAVY_HEAD,
        padding=(0,2)))

    console.print()

    # ================= FILE LIST =================
    ftbl = Table(box=box.SIMPLE_HEAVY, border_style=DIM, expand=True, show_header=True,
                 header_style=f'''bold black on {TEAL}''')

    ftbl.add_column('#', width=4, justify='right', style=f'''bold {GOLD}''')
    ftbl.add_column('FILE', style='bold white')
    ftbl.add_column('SIZE', width=10, justify='right', style=DIM)

    stripe = [TEAL, SKY, PINK, GOLD]

    for i, f in enumerate(files, 1):
        ftbl.add_row(str(i), f'''[bold {stripe[(i-1)%4]}]{f.name}[/]''', _ep_sz(f))

    console.print(Panel(ftbl,
        title=f'''[bold {TEAL}]  📥  INPUT PAK  —  {len(files)} file(s)  [/]''',
        border_style=TEAL,
        box=box.ROUNDED))

    console.print()

    proceed = Prompt.ask(f'''[bold {GOLD}]  Encrypt {len(files)} file(s) with level {enc_level}?[/bold {GOLD}] [dim](y/n)[/dim]''', default='y')

    if proceed.strip().lower() != 'y':
        console.print(f'''  [{DIM}]Cancelled.[/]''')
        return None

    # ================= PROCESS =================
    console.print()

    rows = []
    fail = 0
    ok = 0

    with Progress(
        SpinnerColumn(spinner_name='dots2', style=f'''bold {GOLD}'''),
        TextColumn(f'''[bold {GOLD}]{{task.description}}'''),
        BarColumn(bar_width=None, style=PURPLE, complete_style=GOLD, finished_style=GOLD),
        TaskProgressColumn(style=f'''bold {TEAL}'''),
        TimeElapsedColumn(),
        console=console
    ) as prog:

        task = prog.add_task(f'''Encrypting  (level {enc_level})...''', total=len(files))

        for f in files:
            if _ep_encrypt_v2(f, out_dir/f.name, enc_level, custom_key):
                ok += 1
                rows.append(('✔', f.name, f'''[bold {GOLD}]ENCRYPTED  ✔[/]  [dim](lvl {enc_level})[/dim]'''))
            else:
                fail += 1
                rows.append(('✖', f.name, '[bold red]FAILED  ✖[/]'))

            prog.advance(task)

    # ================= RESULT =================
    console.print()

    rtbl = Table(box=box.SIMPLE_HEAVY, border_style=DIM, expand=True, show_header=True,
                 header_style=f'''bold black on {'green' if fail == 0 else 'yellow'}''')

    rtbl.add_column('', width=3, justify='center')
    rtbl.add_column('FILE', style='white')
    rtbl.add_column('STATUS', justify='center')

    for icon, name, markup in rows:
        c = GOLD if icon == '✔' else 'red'
        rtbl.add_row(f'''[bold {c}]{icon}[/]''', name, markup)

    console.print(rtbl)

    console.print(Panel(
        f'''[green]  ◈  RESULT  ◈  [/]''',
        title=f'''[bold green]  ✔  {ok} file(s) encrypted successfully  [/]''',
        border_style='green',
        box=box.ROUNDED,
        subtitle=f'''[bold green]  ✔ {ok} success[/]   [bold red]✖ {fail} failed  [/]'''
    ))

    console.print(f'''\n  [{DIM}]Output saved to:[/]  [bold {TEAL}]{out_dir}[/bold {TEAL}]\n''')

    Prompt.ask(f'''[{DIM}]Press Enter to return to menu...[/{DIM}]''', default='')

def _ep_op_decrypt():
    MC = '#66ff99'
    DC = '#ffcc66'
    TC = '#00bfff'
    in_dir = BASE_DIR/'ENC_DEC'/'DECRYPT'/'INPUT'
    out_dir = BASE_DIR/'ENC_DEC'/'DECRYPT'/'OUTPUT'
    while True:
        clear_screen()
        show_banner()
        files = _ep_paks(in_dir)
        if not files:
            console.print(Panel(f'''[red]⚠  No .pak / .obb files found![/red]
[white]Place files here:
[cyan]{in_dir}[/cyan][/white]''', title='❗ No Files', border_style='red'))
            time.sleep(1.9)
            return None
        else:
            console.print(Panel(f'''[bold {TC}]DECRYPT PAK[/bold {TC}]\n[{TC}]'''+'──────────────────────────────'+f'''[/]

[{MC}]Input  :[/] [white]{in_dir}[/white]\n[{MC}]Output :[/] [white]{out_dir}[/white]''', border_style='cyan', padding=(1,3)))
            console.print()
            console.print(Panel(f'''[bold {TC}]SELECT DECRYPT TYPE[/bold {TC}]\n[{TC}]'''+'────────────────────────────'+f'''[/]

[bold {MC}][1][/bold {MC}] DECRYPT MINI OBB      [bold {DC}]➛ Decrypt MINI OBB[/bold {DC}]\n[bold {MC}][2][/bold {MC}] DECRYPT ZSDIC         [bold {DC}]➛ Decrypt ZSDIC [/bold {DC}]

[bold red][0][/bold red] BACK''', border_style='cyan', padding=(1,3)))
            choice = Prompt.ask('[bold yellow]Select option[/bold yellow]', choices=['1','2','0'], default='0')
            if choice == '0':
                return None
            else:
                sig = _MINI_BYTES if choice == '1' else _ZSDIC_BYTES
                label = 'MINI OBB' if choice == '1' else 'ZSDIC'
                col = '#4cc9f0' if choice == '1' else '#00f5d4'
                clear_screen()
                show_banner()
                console.print(Panel(f'''[bold {TC}]DECRYPT — {label}[/bold {TC}]\n[{TC}]'''+'──────────────────────────────'+f'''[/]

[{MC}]Input  :[/] [white]{in_dir}[/white]\n[{MC}]Output :[/] [white]{out_dir}[/white]

[dim]Last 48 bytes replaced with {label} signature[/dim]''', border_style='cyan', padding=(1,3)))
                console.print()

                _ep_show_files(files, f'''📥 INPUT  —  {len(files)} file(s)''')
                console.print()
                yn = Prompt.ask(f'''[bold {DC}]Proceed? {len(files)} file(s) → {label} decrypt[/] [dim](y/n)[/dim]''', default='y')
                if yn.strip().lower() != 'y':
                    console.print('[dim]  Cancelled.[/dim]')
                    continue

                console.print()
                rows = []
                fail = 0
                ok = 0
                with Progress(SpinnerColumn(spinner_name='dots2'), TextColumn(f'''[bold {col}]{{task.description}}'''), BarColumn(bar_width=None), TaskProgressColumn(), TimeElapsedColumn(), console=console) as prog:
                    task = prog.add_task(f'''Decrypting ({label})...''', total=len(files))
                    for f in files:
                        if _ep_decrypt(f, out_dir/f.name, sig):
                            ok += 1
                            rows.append(('✔', f.name, f'''[bold {col}]DECRYPTED ✔[/]  [dim]({label})[/dim]'''))
                        else:
                            fail += 1
                            rows.append(('✖', f.name, '[bold red]FAILED ✖[/]'))

                        prog.advance(task)

                console.print()
                _ep_show_result(rows, f'''📊 DECRYPT RESULT — {label}''', ok, fail)
                console.print(f'''  [dim]Output:[/]  [cyan]{out_dir}[/cyan]\n''')
                Prompt.ask('\n[white]Press Enter to return to menu...[/white]', default='')
                continue

def handle_encrypt_pak_tool():
  MC = '#66ff99'
  DC = '#ffcc66'
  TC = '#00bfff'
  while True:
    clear_screen()
    show_banner()
    console.print(Panel(f'''[bold {TC}]ENCRYPT & DECRYPT OBB[/bold {TC}]\n[{TC}]'''+'──────────────────────────────'+f'''[/]

[bold {MC}][1][/bold {MC}] NORMAL ENCRYPTION      [bold {DC}]➛ Standard Encryption[/bold {DC}]\n[bold {MC}][2][/bold {MC}] CUSTOM ENCRYPTION      [bold {DC}]➛ Custom Level + Custom Key[/bold {DC}]\n[bold {MC}][3][/bold {MC}] DECRYPT PAK            [bold {DC}]➛ Decrypt MINI OBB / ZSDIC[/bold {DC}]
[bold red][0][/bold red] BACK TO MAIN MENU''',border_style='cyan',padding=(1,3)))
    choice = Prompt.ask('[bold yellow]Select option[/bold yellow]',choices=['1','2','3','0'],default='0')
    if choice == '0':
      return None
    else:
      if choice == '1':
        _ep_op_normal_enc()
      else:
        if choice == '2':
          _ep_op_custom_enc()
        else:
          if choice == '3':
            _ep_op_decrypt()
          

      continue
#================ MAIN MENU FUNCTION ==================
def main():
  '''Main function.'''
  create_folder_structure()
  while True:
    clear_screen()
    show_banner()
    MENU_COLOR = '#66ff99'
    DESC_COLOR = '#ffcc66'
    TITLE_COLOR = '#00bfff'
    main_menu_panel = Panel(f'''[bold {DESC_COLOR}]MAIN MENU[/bold {DESC_COLOR}]

[bold {MENU_COLOR}][1][/bold {MENU_COLOR}] ZSDIC TOOL           [bold {DESC_COLOR}]➛ ZSDIC OBB Tools[/bold {DESC_COLOR}]
[bold {MENU_COLOR}][2][/bold {MENU_COLOR}] MINI OBB TOOL        [bold {DESC_COLOR}]➛ MINI OBB Tools[/bold {DESC_COLOR}]
[bold {MENU_COLOR}][3][/bold {MENU_COLOR}] OD PAK TOOL          [bold {DESC_COLOR}]➛ OD PAK Tools[/bold {DESC_COLOR}]
[bold {MENU_COLOR}][4][/bold {MENU_COLOR}] GAME PATCH TOOL      [bold {DESC_COLOR}]➛ Game Patch Tools[/bold {DESC_COLOR}]
[bold {MENU_COLOR}][5][/bold {MENU_COLOR}] AUTO 120FPS          [bold {DESC_COLOR}]➛ Auto 120FPS Mod[/bold {DESC_COLOR}]
[bold {MENU_COLOR}][6][/bold {MENU_COLOR}] ANTIRESET TOOL       [bold {DESC_COLOR}]➛ Antireset Tools[/bold {DESC_COLOR}]
[bold {MENU_COLOR}][7][/bold {MENU_COLOR}] AUTO CONFIGURATION   [bold {DESC_COLOR}]➛ Smart Preset[/bold {DESC_COLOR}]
[bold {MENU_COLOR}][8][/bold {MENU_COLOR}] SPLIT & MERGE FILES  [bold {DESC_COLOR}]➛ Split & Merge Files In 64kb[/bold {DESC_COLOR}]
[bold {MENU_COLOR}][9][/bold {MENU_COLOR}] ENCRYPT PAK TOOL     [bold {DESC_COLOR}]➛ Encrypt PAK Tool[/bold {DESC_COLOR}]
[bold {MENU_COLOR}][10][/bold {MENU_COLOR}]SM4 AUTO FIND        [bold {DESC_COLOR}]➛ Update Internaly Sm4[/bold {DESC_COLOR}]
[bold red][0][/bold red] EXIT''',border_style='cyan',padding=(1,3))
    console.print(main_menu_panel)
    try:
      choice = Prompt.ask('[bold yellow]Select option[/bold yellow] ',default='0')
    except KeyboardInterrupt:
      console.print(Panel('[red]❌ Operation cancelled[/red]',border_style='red'))
      time.sleep(1.2)
      return None

    if choice == '1':
      show_type_menu('ZSDIC','ZSDIC TOOL')
    else:
      if choice == '2':
        show_type_menu('MINI_OBB','MINI OBB TOOL')
      else:
        if choice == '3':
          show_type_menu('OD_PAK','OD PAK TOOL')
        else:
          if choice == '4':
            show_type_menu('GAMEPATCH','GAME PATCH TOOL')
          else:
            if choice == '5':
              handle_auto_120fps()
            else:
              if choice == '6':
                handle_antireset_tool()
              else:
                if choice == '7':
                  auto_configuration_menu()
                else:
                  if choice == '8':
                    file_split_merge_menu()
                  else:
                    if choice == '9':
                      handle_encrypt_pak_tool()
                    else:
                     if choice == '10':
                       sm4_secret_finder_menu("SM4_UTILITY", BASE_DIR)
                     else:
                      if choice == '0':
                        console.print(Panel('[bold green]🎉 Thank you for using SRCHUB![/bold green]',border_style='green'))
                        time.sleep(1.5)
                        clear_screen()
                        return None
#================ LOGIN OFF \ ON FUNCTION =================
if __name__ == '__main__':
  print('⏰ Premium time limiter activated...')
  #Temporarily disabled login
  #login_system = PremiumLoginSystem()
  #if not login_system.login():
   #print('Login failed. Exiting...')
   #exit()

  main()

#© 2025-2026 Copyright XThrlen