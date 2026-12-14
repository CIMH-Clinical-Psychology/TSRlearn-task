#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
This experiment was created using PsychoPy3 Experiment Builder (v2025.1.1),
    on November 14, 2026, at 14:22
If you publish work using this script the most relevant publication is:

    Peirce J, Gray JR, Simpson S, MacAskill M, Höchenberger R, Sogo H, Kastman E, Lindeløv JK. (2019) 
        PsychoPy2: Experiments in behavior made easy Behav Res 51: 195. 
        https://doi.org/10.3758/s13428-018-01193-y

"""

# --- Import packages ---
from psychopy import locale_setup
from psychopy import prefs
from psychopy import plugins
plugins.activatePlugins()
prefs.hardware['audioLib'] = 'ptb'
from psychopy import sound, gui, visual, core, data, event, logging, clock, colors, layout, hardware
from psychopy.tools import environmenttools
from psychopy.constants import (
    NOT_STARTED, STARTED, PLAYING, PAUSED, STOPPED, STOPPING, FINISHED, PRESSED, 
    RELEASED, FOREVER, priority
)

import numpy as np  # whole numpy lib is available, prepend 'np.'
from numpy import (sin, cos, tan, log, log10, pi, average,
                   sqrt, std, deg2rad, rad2deg, linspace, asarray)
from numpy.random import random, randint, normal, shuffle, choice as randchoice
import os  # handy system and path functions
import sys  # to get file system encoding

from psychopy.hardware import keyboard

# --- Setup global variables (available in all functions) ---
# create a device manager to handle hardware (keyboards, mice, mirophones, speakers, etc.)
deviceManager = hardware.DeviceManager()
# ensure that relative paths start from the same directory as this script
_thisDir = os.path.dirname(os.path.abspath(__file__))
# store info about the experiment session
psychopyVersion = '2025.1.1'
expName = 'TSRlearn_retell_stories'  # from the Builder filename that created this script
expVersion = ''
# a list of functions to run when the experiment ends (starts off blank)
runAtExit = []
# information about this experiment
expInfo = {
    'participant': '0',
    'date|hid': data.getDateStr(),
    'expName|hid': expName,
    'expVersion|hid': expVersion,
    'psychopyVersion|hid': psychopyVersion,
}

# --- Define some variables which will change depending on pilot mode ---
'''
To run in pilot mode, either use the run/pilot toggle in Builder, Coder and Runner, 
or run the experiment with `--pilot` as an argument. To change what pilot 
#mode does, check out the 'Pilot mode' tab in preferences.
'''
# work out from system args whether we are running in pilot mode
PILOTING = core.setPilotModeFromArgs()
# start off with values from experiment settings
_fullScr = True
_winSize = [1536, 864]
# if in pilot mode, apply overrides according to preferences
if PILOTING:
    # force windowed mode
    if prefs.piloting['forceWindowed']:
        _fullScr = False
        # set window size
        _winSize = prefs.piloting['forcedWindowSize']
    # replace default participant ID
    if prefs.piloting['replaceParticipantID']:
        expInfo['participant'] = 'pilot'

def showExpInfoDlg(expInfo):
    """
    Show participant info dialog.
    Parameters
    ==========
    expInfo : dict
        Information about this experiment.
    
    Returns
    ==========
    dict
        Information about this experiment.
    """
    # show participant info dialog
    dlg = gui.DlgFromDict(
        dictionary=expInfo, sortKeys=False, title=expName, alwaysOnTop=True
    )
    if dlg.OK == False:
        core.quit()  # user pressed cancel
    # return expInfo
    return expInfo


def setupData(expInfo, dataDir=None):
    """
    Make an ExperimentHandler to handle trials and saving.
    
    Parameters
    ==========
    expInfo : dict
        Information about this experiment, created by the `setupExpInfo` function.
    dataDir : Path, str or None
        Folder to save the data to, leave as None to create a folder in the current directory.    
    Returns
    ==========
    psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    """
    # remove dialog-specific syntax from expInfo
    for key, val in expInfo.copy().items():
        newKey, _ = data.utils.parsePipeSyntax(key)
        expInfo[newKey] = expInfo.pop(key)
    
    # data file name stem = absolute path + name; later add .psyexp, .csv, .log, etc
    if dataDir is None:
        dataDir = _thisDir
    filename = u'data/%s_%s_%s' % (expInfo['participant'], expName, expInfo['date'])
    # make sure filename is relative to dataDir
    if os.path.isabs(filename):
        dataDir = os.path.commonprefix([dataDir, filename])
        filename = os.path.relpath(filename, dataDir)
    
    # an ExperimentHandler isn't essential but helps with data saving
    thisExp = data.ExperimentHandler(
        name=expName, version=expVersion,
        extraInfo=expInfo, runtimeInfo=None,
        originPath='C:\\sync_folder\\TSRlearn-task\\psychopy_exp_files\\TSRlearn_retell_stories_lastrun.py',
        savePickle=True, saveWideText=True,
        dataFileName=dataDir + os.sep + filename, sortColumns='time'
    )
    thisExp.setPriority('thisRow.t', priority.CRITICAL)
    thisExp.setPriority('expName', priority.LOW)
    # return experiment handler
    return thisExp


def setupLogging(filename):
    """
    Setup a log file and tell it what level to log at.
    
    Parameters
    ==========
    filename : str or pathlib.Path
        Filename to save log file and data files as, doesn't need an extension.
    
    Returns
    ==========
    psychopy.logging.LogFile
        Text stream to receive inputs from the logging system.
    """
    # set how much information should be printed to the console / app
    if PILOTING:
        logging.console.setLevel(
            prefs.piloting['pilotConsoleLoggingLevel']
        )
    else:
        logging.console.setLevel('warning')
    # save a log file for detail verbose info
    logFile = logging.LogFile(filename+'.log')
    if PILOTING:
        logFile.setLevel(
            prefs.piloting['pilotLoggingLevel']
        )
    else:
        logFile.setLevel(
            logging.getLevel('info')
        )
    
    return logFile


def setupWindow(expInfo=None, win=None):
    """
    Setup the Window
    
    Parameters
    ==========
    expInfo : dict
        Information about this experiment, created by the `setupExpInfo` function.
    win : psychopy.visual.Window
        Window to setup - leave as None to create a new window.
    
    Returns
    ==========
    psychopy.visual.Window
        Window in which to run this experiment.
    """
    if PILOTING:
        logging.debug('Fullscreen settings ignored as running in pilot mode.')
    
    if win is None:
        # if not given a window to setup, make one
        win = visual.Window(
            size=_winSize, fullscr=_fullScr, screen=0,
            winType='pyglet', allowGUI=False, allowStencil=False,
            monitor='testMonitor', color=[0,0,0], colorSpace='rgb',
            backgroundImage='', backgroundFit='none',
            blendMode='avg', useFBO=True,
            units='height',
            checkTiming=False  # we're going to do this ourselves in a moment
        )
    else:
        # if we have a window, just set the attributes which are safe to set
        win.color = [0,0,0]
        win.colorSpace = 'rgb'
        win.backgroundImage = ''
        win.backgroundFit = 'none'
        win.units = 'height'
    if expInfo is not None:
        # get/measure frame rate if not already in expInfo
        if win._monitorFrameRate is None:
            win._monitorFrameRate = win.getActualFrameRate(infoMsg='Attempting to measure frame rate of screen, please wait...')
        expInfo['frameRate'] = win._monitorFrameRate
    win.hideMessage()
    if PILOTING:
        # show a visual indicator if we're in piloting mode
        if prefs.piloting['showPilotingIndicator']:
            win.showPilotingIndicator()
        # always show the mouse in piloting mode
        if prefs.piloting['forceMouseVisible']:
            win.mouseVisible = True
    
    return win


def setupDevices(expInfo, thisExp, win):
    """
    Setup whatever devices are available (mouse, keyboard, speaker, eyetracker, etc.) and add them to 
    the device manager (deviceManager)
    
    Parameters
    ==========
    expInfo : dict
        Information about this experiment, created by the `setupExpInfo` function.
    thisExp : psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    win : psychopy.visual.Window
        Window in which to run this experiment.
    Returns
    ==========
    bool
        True if completed successfully.
    """
    # --- Setup input devices ---
    ioConfig = {}
    ioSession = ioServer = eyetracker = None
    
    # store ioServer object in the device manager
    deviceManager.ioServer = ioServer
    
    # create a default keyboard (e.g. to check for escape)
    if deviceManager.getDevice('defaultKeyboard') is None:
        deviceManager.addDevice(
            deviceClass='keyboard', deviceName='defaultKeyboard', backend='ptb'
        )
    if deviceManager.getDevice('continue_button_2') is None:
        # initialise continue_button_2
        continue_button_2 = deviceManager.addDevice(
            deviceClass='keyboard',
            deviceName='continue_button_2',
        )
    if deviceManager.getDevice('continue_button_3') is None:
        # initialise continue_button_3
        continue_button_3 = deviceManager.addDevice(
            deviceClass='keyboard',
            deviceName='continue_button_3',
        )
    if deviceManager.getDevice('continue_button_4') is None:
        # initialise continue_button_4
        continue_button_4 = deviceManager.addDevice(
            deviceClass='keyboard',
            deviceName='continue_button_4',
        )
    if deviceManager.getDevice('continue_button_5') is None:
        # initialise continue_button_5
        continue_button_5 = deviceManager.addDevice(
            deviceClass='keyboard',
            deviceName='continue_button_5',
        )
    # return True if completed successfully
    return True

def pauseExperiment(thisExp, win=None, timers=[], currentRoutine=None):
    """
    Pause this experiment, preventing the flow from advancing to the next routine until resumed.
    
    Parameters
    ==========
    thisExp : psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    win : psychopy.visual.Window
        Window for this experiment.
    timers : list, tuple
        List of timers to reset once pausing is finished.
    currentRoutine : psychopy.data.Routine
        Current Routine we are in at time of pausing, if any. This object tells PsychoPy what Components to pause/play/dispatch.
    """
    # if we are not paused, do nothing
    if thisExp.status != PAUSED:
        return
    
    # start a timer to figure out how long we're paused for
    pauseTimer = core.Clock()
    # pause any playback components
    if currentRoutine is not None:
        for comp in currentRoutine.getPlaybackComponents():
            comp.pause()
    # make sure we have a keyboard
    defaultKeyboard = deviceManager.getDevice('defaultKeyboard')
    if defaultKeyboard is None:
        defaultKeyboard = deviceManager.addKeyboard(
            deviceClass='keyboard',
            deviceName='defaultKeyboard',
            backend='PsychToolbox',
        )
    # run a while loop while we wait to unpause
    while thisExp.status == PAUSED:
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=['escape']):
            endExperiment(thisExp, win=win)
        # dispatch messages on response components
        if currentRoutine is not None:
            for comp in currentRoutine.getDispatchComponents():
                comp.device.dispatchMessages()
        # sleep 1ms so other threads can execute
        clock.time.sleep(0.001)
    # if stop was requested while paused, quit
    if thisExp.status == FINISHED:
        endExperiment(thisExp, win=win)
    # resume any playback components
    if currentRoutine is not None:
        for comp in currentRoutine.getPlaybackComponents():
            comp.play()
    # reset any timers
    for timer in timers:
        timer.addTime(-pauseTimer.getTime())


def run(expInfo, thisExp, win, globalClock=None, thisSession=None):
    """
    Run the experiment flow.
    
    Parameters
    ==========
    expInfo : dict
        Information about this experiment, created by the `setupExpInfo` function.
    thisExp : psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    psychopy.visual.Window
        Window in which to run this experiment.
    globalClock : psychopy.core.clock.Clock or None
        Clock to get global time from - supply None to make a new one.
    thisSession : psychopy.session.Session or None
        Handle of the Session object this experiment is being run from, if any.
    """
    # mark experiment as started
    thisExp.status = STARTED
    # make sure window is set to foreground to prevent losing focus
    win.winHandle.activate()
    # make sure variables created by exec are available globally
    exec = environmenttools.setExecEnvironment(globals())
    # get device handles from dict of input devices
    ioServer = deviceManager.ioServer
    # get/create a default keyboard (e.g. to check for escape)
    defaultKeyboard = deviceManager.getDevice('defaultKeyboard')
    if defaultKeyboard is None:
        deviceManager.addDevice(
            deviceClass='keyboard', deviceName='defaultKeyboard', backend='PsychToolbox'
        )
    eyetracker = deviceManager.getDevice('eyetracker')
    # make sure we're running in the directory for this experiment
    os.chdir(_thisDir)
    # get filename from ExperimentHandler for convenience
    filename = thisExp.dataFileName
    frameTolerance = 0.001  # how close to onset before 'same' frame
    endExpNow = False  # flag for 'escape' or other condition => quit the exp
    # get frame duration from frame rate in expInfo
    if 'frameRate' in expInfo and expInfo['frameRate'] is not None:
        frameDur = 1.0 / round(expInfo['frameRate'])
    else:
        frameDur = 1.0 / 60.0  # could not measure, so guess
    
    # Start Code - component code to be run after the window creation
    
    # --- Initialize components for Routine "exp_settings" ---
    # Run 'Begin Experiment' code from import_packages
    
    
    from pathlib import Path
    import csv
    import numpy as np
    import atexit
    import random
    # Run 'Begin Experiment' code from set_variables
    font_name = "Open Sans"
    font_size = 0.03
    
    language = "german" 
    left_key ="g"
    up_key = "r"
    right_key = "b"
    down_key = "y"
    
    allowed_keys = [left_key, up_key, right_key, down_key]
    
    fast_img_dur = 0.112 # [s]
    mask_dur = 0.048 # [s]
    fast_img_repetitions = 30
    # Run 'Begin Experiment' code from set_trigger_numbers
    
    # define which trigger numbers to send
    trigger_dict = {
    "start/end": 255,
    "context image presentation": 166,
    "fixation cross": 94,
    "fixation cross end": 96,
    
    "question remember": 95,
    "break_start": 81, 
    "break_end": 82
    }
    # Run 'Begin Experiment' code from functions_imports
    
    # log function that saves variables to log file
    def log(*msgs, sep=' ', end='\n'):
        log_file = u'data/%s_%s_%s' % (expInfo['participant'], expName, expInfo['date'] + '_print.log')
        print(*msgs, sep=sep, end=end, flush=True)
    
        # Append to log file
        with open(log_file, 'a') as f:
            f.write(sep.join(str(msg) for msg in msgs) + end)
    
    
    import meg_triggers
    from meg_triggers import send_trigger
    meg_triggers.set_default_duration(0.005)
    meg_triggers.set_default_reset_value(0)  # set the value the trigger channel returns to for neutral state
    # meg_triggers.enable_printing()     
    # Run 'Begin Experiment' code from bids_logging_functions
    # --- BIDS event logger with trigger logging (TSRlearn_main-blocks) ---
    # Drop-in replacement for the 'Begin Experiment' code of `bids_logging_functions`.
    #
    # Time base: globalClock, the same clock win.getFutureFlipTime(clock=None) uses,
    # so tStartRefresh and trigger timestamps are directly comparable.
    # Onsets are relative to t0 (logger creation), so they start near 0.
    #
    # NOTE: do NOT import STARTED / FINISHED / core here. Builder pastes this block
    # inside run(), so an import would make those names local to run() and break
    # `thisExp.status = STARTED` at the top of the function (UnboundLocalError).
    # Path / csv / numpy / atexit are already imported by `import_packages`.
    
    
    class BIDSLogger:
        def __init__(self, win, clock, default_cols=None,
                     send_fn=None, log_trigger_rows=True):
            """
            win              : the PsychoPy window (needed for callOnFlip)
            clock            : globalClock - MUST be the clock the window uses
            send_fn          : meg_triggers.send_trigger
            log_trigger_rows : if True, every trigger also gets its own row
            """
            self.win = win
            self.clock = clock
            self.send_fn = send_fn
            self.log_trigger_rows = log_trigger_rows
    
            self.rows = []
            self.active = {}      # stim -> row index (open, awaiting offset)
            self.pending = {}     # stim -> trigger fired before its row existed
            self.defaults = default_cols or {}
            if clock is None:
                raise ValueError("BIDSLogger needs globalClock, otherwise onsets "
                                 "and triggers end up on different time bases.")
            self.t0 = self.now()
    
            self.col_order = [
                "subject", "trial_type", "block_name", "sequence_name",
                "route_num",
                "trial_num",
                "component_label",
                "concept_label", "concept_exemplar",
                "onset", "duration",
                "type_of_stimulus",
                "trigger_value", "trigger_onset", "trigger_delay",
                "response_time", "press_onset_est", "response",
                "response_meaning", "expected_response",
                "correct", "distance_correct",
            ]
    
        # ------------------------------------------------------------ timing --
        def now(self):
            """Current time on the SAME clock as tStartRefresh."""
            return float(self.clock.getTime(format='float'))
    
        def _rel(self, t):
            return float(t - self.t0)
    
        # ------------------------------------------------------- stimulus log --
        def schedule_onset(self, stim, **extra_cols):
            """Call every frame; logs on the first frame the stim is STARTED."""
            if getattr(stim, "status", None) == STARTED and stim not in self.active:
                t_on = getattr(stim, "tStartRefresh", None)
                if t_on is None:
                    t_on = self.now()
    
                row = {"onset": self._rel(t_on), "duration": np.nan}
                row.update(self.defaults)
                row.update(extra_cols)
    
                trig = self.pending.pop(stim, None)
                if trig is not None:
                    self._attach_trigger(row, trig["value"], trig["t"])
    
                self.rows.append(row)
                self.active[stim] = len(self.rows) - 1
    
        def mark_offset(self, stim):
            """Call in End Routine; closes the row and computes duration."""
            if getattr(stim, "status", None) == FINISHED and stim in self.active:
                idx = self.active.pop(stim)
                t_off = getattr(stim, "tStopRefresh", None)
                if t_off is None:
                    t_off = self.now()
                self.rows[idx]["duration"] = self._rel(t_off) - self.rows[idx]["onset"]
            else:
                # never finished cleanly - free it so the next trial can reopen it
                self.active.pop(stim, None)
    
        def close_trial(self):
            """
            Call at the end of each trial. Components that never reach FINISHED
            (routine ended early by a response or animation) would otherwise stay
            in `active` forever and every later schedule_onset() for them would be
            silently skipped.
            """
            t_now = self.now()
            for stim, idx in list(self.active.items()):
                if np.isnan(self.rows[idx].get("duration", np.nan)):
                    self.rows[idx]["duration"] = self._rel(t_now) - self.rows[idx]["onset"]
                    self.rows[idx]["truncated"] = 1
            self.active.clear()
            self.pending.clear()
    
        def add_instant(self, given_name, onset=None, **extra_cols):
            """
            One-shot event with no duration, e.g. a button press.
    
            onset : absolute time on self.clock. Pass this for anything logged
                    later than it happened.
            """
            t = self.now() if onset is None else float(onset)
            row = {"onset": self._rel(t), "duration": 0.0,
                   "type_of_stimulus": given_name}
            row.update(self.defaults)
            row.update(extra_cols)
            self.rows.append(row)
    
        # -------------------------------------------------------- trigger log --
        def trigger(self, value, stim=None, label=None, on_flip=True, **extra):
            """
            Send a trigger and log when it was sent.
    
            stim     : link the trigger to this stimulus's row, adding
                       trigger_value / trigger_onset / trigger_delay to it
            label    : component_label for the standalone trigger row
            on_flip  : True  -> fire via win.callOnFlip, i.e. immediately after the
                                buffer swap. Use for anything screen-locked.
                       False -> fire right now. Use for responses and for triggers
                                at the very end of a routine.
            """
            value = int(value)
    
            def _fire():
                t = self.now()                     # timestamp before the send
                try:
                    if self.send_fn is not None:
                        self.send_fn(value)
                except Exception as e:
                    # never let a port error swallow the remaining flip callbacks
                    # (clock.reset / clearEvents are registered on the same flip)
                    print(f"[trigger] send failed for {value}: {e}")
                self._record_trigger(value, t, stim=stim, label=label, **extra)
    
            if on_flip and self.win is not None:
                self.win.callOnFlip(_fire)
            else:
                _fire()
    
        def _attach_trigger(self, row, value, t_abs):
            row["trigger_value"] = value
            row["trigger_onset"] = self._rel(t_abs)
            row["trigger_delay"] = row["trigger_onset"] - row["onset"]
    
        def _record_trigger(self, value, t_abs, stim=None, label=None, **extra):
            if stim is not None:
                if stim in self.active:
                    self._attach_trigger(self.rows[self.active[stim]], value, t_abs)
                else:
                    self.pending[stim] = {"value": value, "t": t_abs}
    
            if self.log_trigger_rows:
                row = {"onset": self._rel(t_abs), "duration": 0.0,
                       "type_of_stimulus": "trigger",
                       "component_label": label or "trigger",
                       "trigger_value": value}
                row.update(self.defaults)
                row.update(extra)
                self.rows.append(row)
    
        # -------------------------------------------------------------- output --
        def save(self, filename_base):
            out = Path(filename_base).with_suffix("")
            out = out.parent / (out.name + "_events.tsv")
    
            all_keys = list(self.col_order)
            for r in self.rows:
                for k in r.keys():
                    if k not in all_keys:
                        all_keys.append(k)
    
            # BIDS requires onset-sorted rows; sort a copy so live indices stay valid
            rows_sorted = sorted(self.rows, key=lambda r: r.get("onset", 0.0))
    
            with open(out, "w", newline="", encoding="utf-8") as f:
                w = csv.DictWriter(f, fieldnames=all_keys, delimiter="\t",
                                   extrasaction="ignore")
                w.writeheader()
                for r in rows_sorted:
                    out_row = {}
                    for k in all_keys:
                        v = r.get(k)
                        if v is None or (isinstance(v, float) and np.isnan(v)):
                            out_row[k] = "n/a"
                        else:
                            out_row[k] = v
                    w.writerow(out_row)
    
            return str(out)
    
        def trigger_report(self):
            """Console summary of stimulus-to-trigger delays, per label."""
            from collections import defaultdict
            by_label = defaultdict(list)
            for r in self.rows:
                if (r.get("trigger_delay") is not None
                        and r.get("type_of_stimulus") != "trigger"):
                    by_label[r.get("component_label", "?")].append(
                        r["trigger_delay"] * 1000)
            lines = []
            for lab, d in sorted(by_label.items()):
                d = np.asarray(d)
                lines.append(f"{lab:>24s}  n={len(d):4d}  "
                             f"median={np.median(d):7.3f} ms  "
                             f"IQR=[{np.percentile(d,25):.3f}, {np.percentile(d,75):.3f}]  "
                             f"max={d.max():7.3f}")
            return "\n".join(lines) if lines else "no linked triggers logged"
    
    
    bids = None
    
    
    def _bids_autosave():
        try:
            if bids and hasattr(bids, "rows"):
                out = bids.save(thisExp.dataFileName)
                print(f"[autosave] BIDS events written to: {out}")
                print(bids.trigger_report())
        except Exception as e:
            print(f"[autosave] Failed to save BIDS events: {e}")
    
    # --- Initialize components for Routine "remember_story_instruction" ---
    instruction_story1 = visual.TextStim(win=win, name='instruction_story1',
        text=None,
        font=font_name,
        pos=(0, 0), draggable=False, height=font_size, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-2.0);
    continue_button_2 = keyboard.Keyboard(deviceName='continue_button_2')
    
    # --- Initialize components for Routine "remember_story_instruction2" ---
    instruction_story2 = visual.TextStim(win=win, name='instruction_story2',
        text=None,
        font=font_name,
        pos=(0, 0), draggable=False, height=font_size, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    continue_button_3 = keyboard.Keyboard(deviceName='continue_button_3')
    
    # --- Initialize components for Routine "remember_story_instruction3" ---
    instruction_story3 = visual.TextStim(win=win, name='instruction_story3',
        text=None,
        font=font_name,
        pos=(0, 0), draggable=False, height=font_size, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    continue_button_4 = keyboard.Keyboard(deviceName='continue_button_4')
    
    # --- Initialize components for Routine "context_image_story" ---
    image_2 = visual.ImageStim(
        win=win,
        name='image_2', 
        image='default.png', mask=None, anchor='center',
        ori=0.0, pos=(0, 0), draggable=False, size=(0.5, 0.5),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-1.0)
    
    # --- Initialize components for Routine "fixation_story" ---
    fix_cross_2 = visual.TextStim(win=win, name='fix_cross_2',
        text='+',
        font='font_name',
        pos=(0, 0), draggable=False, height=font_size, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-1.0);
    
    # --- Initialize components for Routine "instruction_end" ---
    instruction_part7 = visual.TextStim(win=win, name='instruction_part7',
        text=None,
        font='Arial',
        pos=(0, 0), draggable=False, height=0.03, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-1.0);
    # Run 'Begin Experiment' code from instruction_part7_text
    
    
    continue_button_5 = keyboard.Keyboard(deviceName='continue_button_5')
    
    # create some handy timers
    
    # global clock to track the time since experiment started
    if globalClock is None:
        # create a clock if not given one
        globalClock = core.Clock()
    if isinstance(globalClock, str):
        # if given a string, make a clock accoridng to it
        if globalClock == 'float':
            # get timestamps as a simple value
            globalClock = core.Clock(format='float')
        elif globalClock == 'iso':
            # get timestamps in ISO format
            globalClock = core.Clock(format='%Y-%m-%d_%H:%M:%S.%f%z')
        else:
            # get timestamps in a custom format
            globalClock = core.Clock(format=globalClock)
    if ioServer is not None:
        ioServer.syncClock(globalClock)
    logging.setDefaultClock(globalClock)
    # routine timer to track time remaining of each (possibly non-slip) routine
    routineTimer = core.Clock()
    win.flip()  # flip window to reset last flip timer
    # store the exact time the global clock started
    expInfo['expStart'] = data.getDateStr(
        format='%Y-%m-%d %Hh%M.%S.%f %z', fractionalSecondDigits=6
    )
    
    # --- Prepare to start Routine "exp_settings" ---
    # create an object to store info about Routine exp_settings
    exp_settings = data.Routine(
        name='exp_settings',
        components=[],
    )
    exp_settings.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # Run 'Begin Routine' code from set_ppt_id
    ppt_id = f"{int(expInfo['participant']):02d}"
    
    # Run 'Begin Routine' code from bids_logging_functions
    # Create the logger once
    bids = BIDSLogger(
        win=win,
        clock=globalClock,
        send_fn=send_trigger,
        default_cols=dict(subject=expInfo.get("participant"))
    )
    
    # write a header-only file immediately so each start creates a file
    _ = bids.save(thisExp.dataFileName)
    
    # atexit autosave: runs on normal finish AND on ESC (core.quit)
    atexit.register(_bids_autosave)
    # store start times for exp_settings
    exp_settings.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    exp_settings.tStart = globalClock.getTime(format='float')
    exp_settings.status = STARTED
    thisExp.addData('exp_settings.started', exp_settings.tStart)
    exp_settings.maxDuration = None
    # keep track of which components have finished
    exp_settingsComponents = exp_settings.components
    for thisComponent in exp_settings.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "exp_settings" ---
    exp_settings.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer, globalClock], 
                currentRoutine=exp_settings,
            )
            # skip the frame we paused on
            continue
        
        # check if all components have finished
        if not continueRoutine:  # a component has requested a forced-end of Routine
            exp_settings.forceEnded = routineForceEnded = True
            break
        continueRoutine = False  # will revert to True if at least one component still running
        for thisComponent in exp_settings.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "exp_settings" ---
    for thisComponent in exp_settings.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for exp_settings
    exp_settings.tStop = globalClock.getTime(format='float')
    exp_settings.tStopRefresh = tThisFlipGlobal
    thisExp.addData('exp_settings.stopped', exp_settings.tStop)
    thisExp.nextEntry()
    # the Routine "exp_settings" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    
    # --- Prepare to start Routine "remember_story_instruction" ---
    # create an object to store info about Routine remember_story_instruction
    remember_story_instruction = data.Routine(
        name='remember_story_instruction',
        components=[instruction_story1, continue_button_2],
    )
    remember_story_instruction.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # Run 'Begin Routine' code from set_trigger_startexp
    
    trigNumber = trigger_dict["start/end"]
    
    
    # Run 'Begin Routine' code from story_whole_instruction
    story_instr = {
        "german": [
            "Sie sehen nun die Hintergrundbilder aus der Aufgabe noch einmal.\n"
            "Jedes Hintergrundbild wird einmal gezeigt, danach erscheint ein\n"
            "Fixationskreuz. Solange das Kreuz zu sehen ist (15 Sekunden),\n"
            "erinnern Sie sich bitte an die Geschichte, die Sie sich beim Lernen\n"
            "ausgedacht haben, um sich die Bildsequenz zu diesem Hintergrundbild\n"
            "zu merken.\n\n"
            "[Drücken Sie eine beliebige Taste, um fortzufahren.]",
    
            "Während der 15 Sekunden:\n\n"
            "• Gehen Sie die Geschichte vom Anfang bis zum Ende durch,\n"
            "in der Reihenfolge der Bilder.\n\n"
            "• Wenn Sie am Ende angekommen sind, bevor das Kreuz verschwindet,\n"
            "beginnen Sie die Geschichte wieder von vorn.\n\n"
            "[Drücken Sie eine beliebige Taste, um fortzufahren.]",
    
            
            "• Wenn Ihnen ein Teil der Geschichte nicht einfällt, machen Sie mit\n"
            "dem nächsten Teil weiter, an den Sie sich erinnern.\n\n"
            "Schauen Sie dabei auf das Kreuz und denken Sie an nichts anderes.\n\n"
            "[Drücken Sie eine beliebige Taste, wenn Sie bereit sind.]",
        ],
        "english": [
            "You will now see the background images from the task again. "
            "Each background image is shown once, followed by a fixation cross.\n\n"
            "While the cross is on screen (15 seconds), recall the story you\n"
            "made up during learning to remember the image sequence for this\n"
            "background image.\n\n"
            "[Press any key to continue.]",
    
            "During the 15 seconds:\n\n"
            "• Go through the story from beginning to end, in the order\n"
            "of the images.\n\n"
            "• If you reach the end before the cross disappears,\n"
            "start the story again from the beginning.\n\n"
            "[Press any key to continue.]",
    
            "• If you cannot remember part of the story,\n"
            "continue with the next part you remember.\n\n"
            "Keep your eyes on the cross and do not\n"
            "think about anything else.\n\n"
            "[Press any key when you are ready.]",
        ],
        "french": [
            "Vous allez revoir les images de fond de la tâche. "
            "Chaque image de fond est présentée une fois,\n"
            "puis une croix de fixation apparaît.\n\n"
            "Tant que la croix est affichée (15 secondes),\n"
            "rappelez-vous l’histoire que vous avez "
            "inventée pendant l’apprentissage pour mémoriser\n"
            "la séquence d’images associée à cette "
            "image de fond.\n\n"
            "[Appuyez sur une touche pour continuer.]",
    
            "Pendant les 15 secondes :\n\n"
            "• Parcourez l’histoire du début à la fin,\n"
            "dans l’ordre des images.\n\n"
           "• Si vous arrivez à la fin avant que la croix\n"
           "ne disparaisse, recommencez l’histoire "
            "depuis le début.\n\n"
            "[Appuyez sur une touche pour continuer.]",
    
    
            "• Si vous ne vous souvenez plus d’une partie de l’histoire,\n"
            "continuez avec la partie "
            "suivante dont vous vous souvenez.\n\n"
            "Gardez les yeux sur la croix et ne pensez à rien d’autre.\n\n"
            "[Appuyez sur une touche lorsque vous êtes prêt(e).]",
        ],
    }
    # Run 'Begin Routine' code from set_text_instruction_story1
    instruction_story1.text = story_instr[language][0]   # routine 1: what happens
    
    # create starting attributes for continue_button_2
    continue_button_2.keys = []
    continue_button_2.rt = []
    _continue_button_2_allKeys = []
    # allowedKeys looks like a variable, so make sure it exists locally
    if 'allowed_keys' in globals():
        allowed_keys = globals()['allowed_keys']
    # store start times for remember_story_instruction
    remember_story_instruction.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    remember_story_instruction.tStart = globalClock.getTime(format='float')
    remember_story_instruction.status = STARTED
    thisExp.addData('remember_story_instruction.started', remember_story_instruction.tStart)
    remember_story_instruction.maxDuration = None
    # keep track of which components have finished
    remember_story_instructionComponents = remember_story_instruction.components
    for thisComponent in remember_story_instruction.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "remember_story_instruction" ---
    remember_story_instruction.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        # Run 'Each Frame' code from set_trigger_startexp
        if frameN == 0:
            bids.trigger(trigNumber, stim=instruction_story1, label="retell_context_img_pres")
        
        
        # *instruction_story1* updates
        
        # if instruction_story1 is starting this frame...
        if instruction_story1.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            instruction_story1.frameNStart = frameN  # exact frame index
            instruction_story1.tStart = t  # local t and not account for scr refresh
            instruction_story1.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(instruction_story1, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'instruction_story1.started')
            # update status
            instruction_story1.status = STARTED
            instruction_story1.setAutoDraw(True)
        
        # if instruction_story1 is active this frame...
        if instruction_story1.status == STARTED:
            # update params
            pass
        
        # *continue_button_2* updates
        waitOnFlip = False
        
        # if continue_button_2 is starting this frame...
        if continue_button_2.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            continue_button_2.frameNStart = frameN  # exact frame index
            continue_button_2.tStart = t  # local t and not account for scr refresh
            continue_button_2.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(continue_button_2, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'continue_button_2.started')
            # update status
            continue_button_2.status = STARTED
            # allowed keys looks like a variable named `allowed_keys`
            if not type(allowed_keys) in [list, tuple, np.ndarray]:
                if not isinstance(allowed_keys, str):
                    allowed_keys = str(allowed_keys)
                elif not ',' in allowed_keys:
                    allowed_keys = (allowed_keys,)
                else:
                    allowed_keys = eval(allowed_keys)
            # keyboard checking is just starting
            waitOnFlip = True
            win.callOnFlip(continue_button_2.clock.reset)  # t=0 on next screen flip
            win.callOnFlip(continue_button_2.clearEvents, eventType='keyboard')  # clear events on next screen flip
        if continue_button_2.status == STARTED and not waitOnFlip:
            theseKeys = continue_button_2.getKeys(keyList=list(allowed_keys), ignoreKeys=["escape"], waitRelease=True)
            _continue_button_2_allKeys.extend(theseKeys)
            if len(_continue_button_2_allKeys):
                continue_button_2.keys = _continue_button_2_allKeys[-1].name  # just the last key pressed
                continue_button_2.rt = _continue_button_2_allKeys[-1].rt
                continue_button_2.duration = _continue_button_2_allKeys[-1].duration
                # a response ends the routine
                continueRoutine = False
        # Run 'Each Frame' code from bids_instruc
        ## schedule bids trigger setting
        
        bids.schedule_onset(instruction_story1,
                                type_of_stimulus="instructions",
                                component_label="instruction_story_remembering")
        
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer, globalClock], 
                currentRoutine=remember_story_instruction,
            )
            # skip the frame we paused on
            continue
        
        # check if all components have finished
        if not continueRoutine:  # a component has requested a forced-end of Routine
            remember_story_instruction.forceEnded = routineForceEnded = True
            break
        continueRoutine = False  # will revert to True if at least one component still running
        for thisComponent in remember_story_instruction.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "remember_story_instruction" ---
    for thisComponent in remember_story_instruction.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for remember_story_instruction
    remember_story_instruction.tStop = globalClock.getTime(format='float')
    remember_story_instruction.tStopRefresh = tThisFlipGlobal
    thisExp.addData('remember_story_instruction.stopped', remember_story_instruction.tStop)
    # check responses
    if continue_button_2.keys in ['', [], None]:  # No response was made
        continue_button_2.keys = None
    thisExp.addData('continue_button_2.keys',continue_button_2.keys)
    if continue_button_2.keys != None:  # we had a response
        thisExp.addData('continue_button_2.rt', continue_button_2.rt)
        thisExp.addData('continue_button_2.duration', continue_button_2.duration)
    # Run 'End Routine' code from bids_instruc
    # log offset at last frame of routine
    
    bids.mark_offset(instruction_story1)
    
    thisExp.nextEntry()
    # the Routine "remember_story_instruction" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    
    # --- Prepare to start Routine "remember_story_instruction2" ---
    # create an object to store info about Routine remember_story_instruction2
    remember_story_instruction2 = data.Routine(
        name='remember_story_instruction2',
        components=[instruction_story2, continue_button_3],
    )
    remember_story_instruction2.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # Run 'Begin Routine' code from set_text_instruction_story2
    instruction_story2.text = story_instr[language][1]   
    
    # create starting attributes for continue_button_3
    continue_button_3.keys = []
    continue_button_3.rt = []
    _continue_button_3_allKeys = []
    # allowedKeys looks like a variable, so make sure it exists locally
    if 'allowed_keys' in globals():
        allowed_keys = globals()['allowed_keys']
    # store start times for remember_story_instruction2
    remember_story_instruction2.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    remember_story_instruction2.tStart = globalClock.getTime(format='float')
    remember_story_instruction2.status = STARTED
    thisExp.addData('remember_story_instruction2.started', remember_story_instruction2.tStart)
    remember_story_instruction2.maxDuration = None
    # keep track of which components have finished
    remember_story_instruction2Components = remember_story_instruction2.components
    for thisComponent in remember_story_instruction2.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "remember_story_instruction2" ---
    remember_story_instruction2.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *instruction_story2* updates
        
        # if instruction_story2 is starting this frame...
        if instruction_story2.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            instruction_story2.frameNStart = frameN  # exact frame index
            instruction_story2.tStart = t  # local t and not account for scr refresh
            instruction_story2.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(instruction_story2, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'instruction_story2.started')
            # update status
            instruction_story2.status = STARTED
            instruction_story2.setAutoDraw(True)
        
        # if instruction_story2 is active this frame...
        if instruction_story2.status == STARTED:
            # update params
            pass
        
        # *continue_button_3* updates
        waitOnFlip = False
        
        # if continue_button_3 is starting this frame...
        if continue_button_3.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            continue_button_3.frameNStart = frameN  # exact frame index
            continue_button_3.tStart = t  # local t and not account for scr refresh
            continue_button_3.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(continue_button_3, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'continue_button_3.started')
            # update status
            continue_button_3.status = STARTED
            # allowed keys looks like a variable named `allowed_keys`
            if not type(allowed_keys) in [list, tuple, np.ndarray]:
                if not isinstance(allowed_keys, str):
                    allowed_keys = str(allowed_keys)
                elif not ',' in allowed_keys:
                    allowed_keys = (allowed_keys,)
                else:
                    allowed_keys = eval(allowed_keys)
            # keyboard checking is just starting
            waitOnFlip = True
            win.callOnFlip(continue_button_3.clock.reset)  # t=0 on next screen flip
            win.callOnFlip(continue_button_3.clearEvents, eventType='keyboard')  # clear events on next screen flip
        if continue_button_3.status == STARTED and not waitOnFlip:
            theseKeys = continue_button_3.getKeys(keyList=list(allowed_keys), ignoreKeys=["escape"], waitRelease=True)
            _continue_button_3_allKeys.extend(theseKeys)
            if len(_continue_button_3_allKeys):
                continue_button_3.keys = _continue_button_3_allKeys[-1].name  # just the last key pressed
                continue_button_3.rt = _continue_button_3_allKeys[-1].rt
                continue_button_3.duration = _continue_button_3_allKeys[-1].duration
                # a response ends the routine
                continueRoutine = False
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer, globalClock], 
                currentRoutine=remember_story_instruction2,
            )
            # skip the frame we paused on
            continue
        
        # check if all components have finished
        if not continueRoutine:  # a component has requested a forced-end of Routine
            remember_story_instruction2.forceEnded = routineForceEnded = True
            break
        continueRoutine = False  # will revert to True if at least one component still running
        for thisComponent in remember_story_instruction2.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "remember_story_instruction2" ---
    for thisComponent in remember_story_instruction2.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for remember_story_instruction2
    remember_story_instruction2.tStop = globalClock.getTime(format='float')
    remember_story_instruction2.tStopRefresh = tThisFlipGlobal
    thisExp.addData('remember_story_instruction2.stopped', remember_story_instruction2.tStop)
    # check responses
    if continue_button_3.keys in ['', [], None]:  # No response was made
        continue_button_3.keys = None
    thisExp.addData('continue_button_3.keys',continue_button_3.keys)
    if continue_button_3.keys != None:  # we had a response
        thisExp.addData('continue_button_3.rt', continue_button_3.rt)
        thisExp.addData('continue_button_3.duration', continue_button_3.duration)
    thisExp.nextEntry()
    # the Routine "remember_story_instruction2" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    
    # --- Prepare to start Routine "remember_story_instruction3" ---
    # create an object to store info about Routine remember_story_instruction3
    remember_story_instruction3 = data.Routine(
        name='remember_story_instruction3',
        components=[instruction_story3, continue_button_4],
    )
    remember_story_instruction3.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # Run 'Begin Routine' code from set_text_instruction_story3
    instruction_story3.text = story_instr[language][2]   # routine 1: what happens
    
    # create starting attributes for continue_button_4
    continue_button_4.keys = []
    continue_button_4.rt = []
    _continue_button_4_allKeys = []
    # allowedKeys looks like a variable, so make sure it exists locally
    if 'allowed_keys' in globals():
        allowed_keys = globals()['allowed_keys']
    # store start times for remember_story_instruction3
    remember_story_instruction3.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    remember_story_instruction3.tStart = globalClock.getTime(format='float')
    remember_story_instruction3.status = STARTED
    thisExp.addData('remember_story_instruction3.started', remember_story_instruction3.tStart)
    remember_story_instruction3.maxDuration = None
    # keep track of which components have finished
    remember_story_instruction3Components = remember_story_instruction3.components
    for thisComponent in remember_story_instruction3.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "remember_story_instruction3" ---
    remember_story_instruction3.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *instruction_story3* updates
        
        # if instruction_story3 is starting this frame...
        if instruction_story3.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            instruction_story3.frameNStart = frameN  # exact frame index
            instruction_story3.tStart = t  # local t and not account for scr refresh
            instruction_story3.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(instruction_story3, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'instruction_story3.started')
            # update status
            instruction_story3.status = STARTED
            instruction_story3.setAutoDraw(True)
        
        # if instruction_story3 is active this frame...
        if instruction_story3.status == STARTED:
            # update params
            pass
        
        # *continue_button_4* updates
        waitOnFlip = False
        
        # if continue_button_4 is starting this frame...
        if continue_button_4.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            continue_button_4.frameNStart = frameN  # exact frame index
            continue_button_4.tStart = t  # local t and not account for scr refresh
            continue_button_4.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(continue_button_4, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'continue_button_4.started')
            # update status
            continue_button_4.status = STARTED
            # allowed keys looks like a variable named `allowed_keys`
            if not type(allowed_keys) in [list, tuple, np.ndarray]:
                if not isinstance(allowed_keys, str):
                    allowed_keys = str(allowed_keys)
                elif not ',' in allowed_keys:
                    allowed_keys = (allowed_keys,)
                else:
                    allowed_keys = eval(allowed_keys)
            # keyboard checking is just starting
            waitOnFlip = True
            win.callOnFlip(continue_button_4.clock.reset)  # t=0 on next screen flip
            win.callOnFlip(continue_button_4.clearEvents, eventType='keyboard')  # clear events on next screen flip
        if continue_button_4.status == STARTED and not waitOnFlip:
            theseKeys = continue_button_4.getKeys(keyList=list(allowed_keys), ignoreKeys=["escape"], waitRelease=True)
            _continue_button_4_allKeys.extend(theseKeys)
            if len(_continue_button_4_allKeys):
                continue_button_4.keys = _continue_button_4_allKeys[-1].name  # just the last key pressed
                continue_button_4.rt = _continue_button_4_allKeys[-1].rt
                continue_button_4.duration = _continue_button_4_allKeys[-1].duration
                # a response ends the routine
                continueRoutine = False
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer, globalClock], 
                currentRoutine=remember_story_instruction3,
            )
            # skip the frame we paused on
            continue
        
        # check if all components have finished
        if not continueRoutine:  # a component has requested a forced-end of Routine
            remember_story_instruction3.forceEnded = routineForceEnded = True
            break
        continueRoutine = False  # will revert to True if at least one component still running
        for thisComponent in remember_story_instruction3.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "remember_story_instruction3" ---
    for thisComponent in remember_story_instruction3.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for remember_story_instruction3
    remember_story_instruction3.tStop = globalClock.getTime(format='float')
    remember_story_instruction3.tStopRefresh = tThisFlipGlobal
    thisExp.addData('remember_story_instruction3.stopped', remember_story_instruction3.tStop)
    # check responses
    if continue_button_4.keys in ['', [], None]:  # No response was made
        continue_button_4.keys = None
    thisExp.addData('continue_button_4.keys',continue_button_4.keys)
    if continue_button_4.keys != None:  # we had a response
        thisExp.addData('continue_button_4.rt', continue_button_4.rt)
        thisExp.addData('continue_button_4.duration', continue_button_4.duration)
    thisExp.nextEntry()
    # the Routine "remember_story_instruction3" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    
    # set up handler to look after randomisation of conditions etc
    trials_retell_story = data.TrialHandler2(
        name='trials_retell_story',
        nReps=1.0, 
        method='sequential', 
        extraInfo=expInfo, 
        originPath=-1, 
        trialList=data.importConditions(f"sequences/context_order_{ppt_id}.xlsx"), 
        seed=None, 
    )
    thisExp.addLoop(trials_retell_story)  # add the loop to the experiment
    thisTrials_retell_story = trials_retell_story.trialList[0]  # so we can initialise stimuli with some values
    # abbreviate parameter names if possible (e.g. rgb = thisTrials_retell_story.rgb)
    if thisTrials_retell_story != None:
        for paramName in thisTrials_retell_story:
            globals()[paramName] = thisTrials_retell_story[paramName]
    if thisSession is not None:
        # if running in a Session with a Liaison client, send data up to now
        thisSession.sendExperimentData()
    
    for thisTrials_retell_story in trials_retell_story:
        trials_retell_story.status = STARTED
        if hasattr(thisTrials_retell_story, 'status'):
            thisTrials_retell_story.status = STARTED
        currentLoop = trials_retell_story
        thisExp.timestampOnFlip(win, 'thisRow.t', format=globalClock.format)
        if thisSession is not None:
            # if running in a Session with a Liaison client, send data up to now
            thisSession.sendExperimentData()
        # abbreviate parameter names if possible (e.g. rgb = thisTrials_retell_story.rgb)
        if thisTrials_retell_story != None:
            for paramName in thisTrials_retell_story:
                globals()[paramName] = thisTrials_retell_story[paramName]
        
        # --- Prepare to start Routine "context_image_story" ---
        # create an object to store info about Routine context_image_story
        context_image_story = data.Routine(
            name='context_image_story',
            components=[image_2],
        )
        context_image_story.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        # Run 'Begin Routine' code from set_trigger_image_2
        
        
        
        image_2.setImage(image_file_context)
        # store start times for context_image_story
        context_image_story.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        context_image_story.tStart = globalClock.getTime(format='float')
        context_image_story.status = STARTED
        thisExp.addData('context_image_story.started', context_image_story.tStart)
        context_image_story.maxDuration = None
        # keep track of which components have finished
        context_image_storyComponents = context_image_story.components
        for thisComponent in context_image_story.components:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "context_image_story" ---
        context_image_story.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine and routineTimer.getTime() < 1.0:
            # if trial has changed, end Routine now
            if hasattr(thisTrials_retell_story, 'status') and thisTrials_retell_story.status == STOPPING:
                continueRoutine = False
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            # Run 'Each Frame' code from set_trigger_image_2
            if frameN == 0:
                bids.trigger(image_seq_trigger, stim=image_2, label="context_image_retell")
            
            
            # *image_2* updates
            
            # if image_2 is starting this frame...
            if image_2.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                image_2.frameNStart = frameN  # exact frame index
                image_2.tStart = t  # local t and not account for scr refresh
                image_2.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(image_2, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'image_2.started')
                # update status
                image_2.status = STARTED
                image_2.setAutoDraw(True)
            
            # if image_2 is active this frame...
            if image_2.status == STARTED:
                # update params
                pass
            
            # if image_2 is stopping this frame...
            if image_2.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > image_2.tStartRefresh + 1-frameTolerance:
                    # keep track of stop time/frame for later
                    image_2.tStop = t  # not accounting for scr refresh
                    image_2.tStopRefresh = tThisFlipGlobal  # on global time
                    image_2.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'image_2.stopped')
                    # update status
                    image_2.status = FINISHED
                    image_2.setAutoDraw(False)
            # Run 'Each Frame' code from bids_image_2
            
            
            bids.schedule_onset(image_2,
                                    type_of_stimulus="image",
                                    component_label="image_context_story",
            trial_num = trials_retell_story.thisN)
            
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, win=win)
                return
            # pause experiment here if requested
            if thisExp.status == PAUSED:
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[routineTimer, globalClock], 
                    currentRoutine=context_image_story,
                )
                # skip the frame we paused on
                continue
            
            # check if all components have finished
            if not continueRoutine:  # a component has requested a forced-end of Routine
                context_image_story.forceEnded = routineForceEnded = True
                break
            continueRoutine = False  # will revert to True if at least one component still running
            for thisComponent in context_image_story.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "context_image_story" ---
        for thisComponent in context_image_story.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for context_image_story
        context_image_story.tStop = globalClock.getTime(format='float')
        context_image_story.tStopRefresh = tThisFlipGlobal
        thisExp.addData('context_image_story.stopped', context_image_story.tStop)
        # Run 'End Routine' code from bids_image_2
        
        bids.mark_offset(image_2)
        # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
        if context_image_story.maxDurationReached:
            routineTimer.addTime(-context_image_story.maxDuration)
        elif context_image_story.forceEnded:
            routineTimer.reset()
        else:
            routineTimer.addTime(-1.000000)
        
        # --- Prepare to start Routine "fixation_story" ---
        # create an object to store info about Routine fixation_story
        fixation_story = data.Routine(
            name='fixation_story',
            components=[fix_cross_2],
        )
        fixation_story.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        # Run 'Begin Routine' code from set_trigger_fix_cross_2
        
        trig_fix_cross = trigger_dict["fixation cross"]
        trig_fix_cross_end = trigger_dict["fixation cross end"]
        # store start times for fixation_story
        fixation_story.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        fixation_story.tStart = globalClock.getTime(format='float')
        fixation_story.status = STARTED
        thisExp.addData('fixation_story.started', fixation_story.tStart)
        fixation_story.maxDuration = None
        # keep track of which components have finished
        fixation_storyComponents = fixation_story.components
        for thisComponent in fixation_story.components:
            thisComponent.tStart = None
            thisComponent.tStop = None
            thisComponent.tStartRefresh = None
            thisComponent.tStopRefresh = None
            if hasattr(thisComponent, 'status'):
                thisComponent.status = NOT_STARTED
        # reset timers
        t = 0
        _timeToFirstFrame = win.getFutureFlipTime(clock="now")
        frameN = -1
        
        # --- Run Routine "fixation_story" ---
        fixation_story.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine and routineTimer.getTime() < 15.0:
            # if trial has changed, end Routine now
            if hasattr(thisTrials_retell_story, 'status') and thisTrials_retell_story.status == STOPPING:
                continueRoutine = False
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            # Run 'Each Frame' code from set_trigger_fix_cross_2
            if frameN == 0:
                bids.trigger(trig_fix_cross, stim=fix_cross_2, label="fix_cross_retell")
            
            
            # *fix_cross_2* updates
            
            # if fix_cross_2 is starting this frame...
            if fix_cross_2.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                fix_cross_2.frameNStart = frameN  # exact frame index
                fix_cross_2.tStart = t  # local t and not account for scr refresh
                fix_cross_2.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(fix_cross_2, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'fix_cross_2.started')
                # update status
                fix_cross_2.status = STARTED
                fix_cross_2.setAutoDraw(True)
            
            # if fix_cross_2 is active this frame...
            if fix_cross_2.status == STARTED:
                # update params
                pass
            
            # if fix_cross_2 is stopping this frame...
            if fix_cross_2.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > fix_cross_2.tStartRefresh + 15-frameTolerance:
                    # keep track of stop time/frame for later
                    fix_cross_2.tStop = t  # not accounting for scr refresh
                    fix_cross_2.tStopRefresh = tThisFlipGlobal  # on global time
                    fix_cross_2.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'fix_cross_2.stopped')
                    # update status
                    fix_cross_2.status = FINISHED
                    fix_cross_2.setAutoDraw(False)
            # Run 'Each Frame' code from bids_fixation_2
            
            
            bids.schedule_onset(fix_cross_2,
                                    type_of_stimulus="fix_cross",
                                    component_label="fix_cross_remember",
            trial_num = trials_retell_story.thisN)
            
            
            # check for quit (typically the Esc key)
            if defaultKeyboard.getKeys(keyList=["escape"]):
                thisExp.status = FINISHED
            if thisExp.status == FINISHED or endExpNow:
                endExperiment(thisExp, win=win)
                return
            # pause experiment here if requested
            if thisExp.status == PAUSED:
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[routineTimer, globalClock], 
                    currentRoutine=fixation_story,
                )
                # skip the frame we paused on
                continue
            
            # check if all components have finished
            if not continueRoutine:  # a component has requested a forced-end of Routine
                fixation_story.forceEnded = routineForceEnded = True
                break
            continueRoutine = False  # will revert to True if at least one component still running
            for thisComponent in fixation_story.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "fixation_story" ---
        for thisComponent in fixation_story.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for fixation_story
        fixation_story.tStop = globalClock.getTime(format='float')
        fixation_story.tStopRefresh = tThisFlipGlobal
        thisExp.addData('fixation_story.stopped', fixation_story.tStop)
        # Run 'End Routine' code from bids_fixation_2
        
        bids.mark_offset(fix_cross_2)
        # Run 'End Routine' code from set_trigger_fix_cross_end
        bids.trigger(trig_fix_cross_end, stim=fix_cross_2, label="fix_cross_retell_end", on_flip = False)
        
        # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
        if fixation_story.maxDurationReached:
            routineTimer.addTime(-fixation_story.maxDuration)
        elif fixation_story.forceEnded:
            routineTimer.reset()
        else:
            routineTimer.addTime(-15.000000)
        # mark thisTrials_retell_story as finished
        if hasattr(thisTrials_retell_story, 'status'):
            thisTrials_retell_story.status = FINISHED
        # if awaiting a pause, pause now
        if trials_retell_story.status == PAUSED:
            thisExp.status = PAUSED
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[globalClock], 
            )
            # once done pausing, restore running status
            trials_retell_story.status = STARTED
        thisExp.nextEntry()
        
    # completed 1.0 repeats of 'trials_retell_story'
    trials_retell_story.status = FINISHED
    
    if thisSession is not None:
        # if running in a Session with a Liaison client, send data up to now
        thisSession.sendExperimentData()
    
    # --- Prepare to start Routine "instruction_end" ---
    # create an object to store info about Routine instruction_end
    instruction_end = data.Routine(
        name='instruction_end',
        components=[instruction_part7, continue_button_5],
    )
    instruction_end.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # Run 'Begin Routine' code from set_trigger_end
    end_trig = trigger_dict["start/end"]
    # Run 'Begin Routine' code from instruction_part7_text
    if language == "english": 
        instruction_part7.text = (
        "You finished this task block. Good job!\n"
        "Press any key to end this part of the experiment. "
        )
    
    if language == "german": 
        instruction_part7.text = (
        "Sie haben diesen Aufgabenblock abgeschlossen. Gut gemacht!\n"
        "Drücken Sie eine beliebige Taste, um diesen Teil des Experiments zu beenden." )
    
    if language == "french":
        instruction_part7.text = (
        "Vous avez terminé cette partie des exercices. Bravo!\n"
        "Appuyez sur une touche pour terminer cette partie de l'expérience. "
    )
    # create starting attributes for continue_button_5
    continue_button_5.keys = []
    continue_button_5.rt = []
    _continue_button_5_allKeys = []
    # allowedKeys looks like a variable, so make sure it exists locally
    if 'allowed_keys' in globals():
        allowed_keys = globals()['allowed_keys']
    # store start times for instruction_end
    instruction_end.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    instruction_end.tStart = globalClock.getTime(format='float')
    instruction_end.status = STARTED
    thisExp.addData('instruction_end.started', instruction_end.tStart)
    instruction_end.maxDuration = None
    # keep track of which components have finished
    instruction_endComponents = instruction_end.components
    for thisComponent in instruction_end.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "instruction_end" ---
    instruction_end.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        # Run 'Each Frame' code from set_trigger_end
        if frameN == 0:
            bids.trigger(end_trig, stim=instruction_part7, label="retell_context_img_pres")
        
        
        # *instruction_part7* updates
        
        # if instruction_part7 is starting this frame...
        if instruction_part7.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            instruction_part7.frameNStart = frameN  # exact frame index
            instruction_part7.tStart = t  # local t and not account for scr refresh
            instruction_part7.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(instruction_part7, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'instruction_part7.started')
            # update status
            instruction_part7.status = STARTED
            instruction_part7.setAutoDraw(True)
        
        # if instruction_part7 is active this frame...
        if instruction_part7.status == STARTED:
            # update params
            pass
        # Run 'Each Frame' code from bids_instruc_7
        bids.schedule_onset(instruction_part7,
                                type_of_stimulus="instructions",
                                component_label="instruction_part7")
        
        # *continue_button_5* updates
        waitOnFlip = False
        
        # if continue_button_5 is starting this frame...
        if continue_button_5.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            continue_button_5.frameNStart = frameN  # exact frame index
            continue_button_5.tStart = t  # local t and not account for scr refresh
            continue_button_5.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(continue_button_5, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'continue_button_5.started')
            # update status
            continue_button_5.status = STARTED
            # allowed keys looks like a variable named `allowed_keys`
            if not type(allowed_keys) in [list, tuple, np.ndarray]:
                if not isinstance(allowed_keys, str):
                    allowed_keys = str(allowed_keys)
                elif not ',' in allowed_keys:
                    allowed_keys = (allowed_keys,)
                else:
                    allowed_keys = eval(allowed_keys)
            # keyboard checking is just starting
            waitOnFlip = True
            win.callOnFlip(continue_button_5.clock.reset)  # t=0 on next screen flip
            win.callOnFlip(continue_button_5.clearEvents, eventType='keyboard')  # clear events on next screen flip
        if continue_button_5.status == STARTED and not waitOnFlip:
            theseKeys = continue_button_5.getKeys(keyList=list(allowed_keys), ignoreKeys=["escape"], waitRelease=True)
            _continue_button_5_allKeys.extend(theseKeys)
            if len(_continue_button_5_allKeys):
                continue_button_5.keys = _continue_button_5_allKeys[-1].name  # just the last key pressed
                continue_button_5.rt = _continue_button_5_allKeys[-1].rt
                continue_button_5.duration = _continue_button_5_allKeys[-1].duration
                # a response ends the routine
                continueRoutine = False
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer, globalClock], 
                currentRoutine=instruction_end,
            )
            # skip the frame we paused on
            continue
        
        # check if all components have finished
        if not continueRoutine:  # a component has requested a forced-end of Routine
            instruction_end.forceEnded = routineForceEnded = True
            break
        continueRoutine = False  # will revert to True if at least one component still running
        for thisComponent in instruction_end.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "instruction_end" ---
    for thisComponent in instruction_end.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for instruction_end
    instruction_end.tStop = globalClock.getTime(format='float')
    instruction_end.tStopRefresh = tThisFlipGlobal
    thisExp.addData('instruction_end.stopped', instruction_end.tStop)
    # Run 'End Routine' code from bids_instruc_7
    bids.mark_offset(instruction_part7) 
    # check responses
    if continue_button_5.keys in ['', [], None]:  # No response was made
        continue_button_5.keys = None
    thisExp.addData('continue_button_5.keys',continue_button_5.keys)
    if continue_button_5.keys != None:  # we had a response
        thisExp.addData('continue_button_5.rt', continue_button_5.rt)
        thisExp.addData('continue_button_5.duration', continue_button_5.duration)
    thisExp.nextEntry()
    # the Routine "instruction_end" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    
    # mark experiment as finished
    endExperiment(thisExp, win=win)


def saveData(thisExp):
    """
    Save data from this experiment
    
    Parameters
    ==========
    thisExp : psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    """
    filename = thisExp.dataFileName
    # these shouldn't be strictly necessary (should auto-save)
    thisExp.saveAsWideText(filename + '.csv', delim='auto')
    thisExp.saveAsPickle(filename)


def endExperiment(thisExp, win=None):
    """
    End this experiment, performing final shut down operations.
    
    This function does NOT close the window or end the Python process - use `quit` for this.
    
    Parameters
    ==========
    thisExp : psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    win : psychopy.visual.Window
        Window for this experiment.
    """
    if win is not None:
        # remove autodraw from all current components
        win.clearAutoDraw()
        # Flip one final time so any remaining win.callOnFlip() 
        # and win.timeOnFlip() tasks get executed
        win.flip()
    # return console logger level to WARNING
    logging.console.setLevel(logging.WARNING)
    # mark experiment handler as finished
    thisExp.status = FINISHED
    # run any 'at exit' functions
    for fcn in runAtExit:
        fcn()
    logging.flush()


def quit(thisExp, win=None, thisSession=None):
    """
    Fully quit, closing the window and ending the Python process.
    
    Parameters
    ==========
    win : psychopy.visual.Window
        Window to close.
    thisSession : psychopy.session.Session or None
        Handle of the Session object this experiment is being run from, if any.
    """
    thisExp.abort()  # or data files will save again on exit
    # make sure everything is closed down
    if win is not None:
        # Flip one final time so any remaining win.callOnFlip() 
        # and win.timeOnFlip() tasks get executed before quitting
        win.flip()
        win.close()
    logging.flush()
    if thisSession is not None:
        thisSession.stop()
    # terminate Python process
    core.quit()


# if running this experiment as a script...
if __name__ == '__main__':
    # call all functions in order
    expInfo = showExpInfoDlg(expInfo=expInfo)
    thisExp = setupData(expInfo=expInfo)
    logFile = setupLogging(filename=thisExp.dataFileName)
    win = setupWindow(expInfo=expInfo)
    setupDevices(expInfo=expInfo, thisExp=thisExp, win=win)
    run(
        expInfo=expInfo, 
        thisExp=thisExp, 
        win=win,
        globalClock='float'
    )
    saveData(thisExp=thisExp)
    quit(thisExp=thisExp, win=win)
