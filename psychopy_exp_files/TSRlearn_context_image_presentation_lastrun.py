#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
This experiment was created using PsychoPy3 Experiment Builder (v2025.1.1),
    on Dezember 14, 2026, at 13:21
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
expName = 'TSRlearn_context_image_presentation'  # from the Builder filename that created this script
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
        originPath='C:\\sync_folder\\TSRlearn-task\\psychopy_exp_files\\TSRlearn_context_image_presentation_lastrun.py',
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
    if deviceManager.getDevice('continue_button') is None:
        # initialise continue_button
        continue_button = deviceManager.addDevice(
            deviceClass='keyboard',
            deviceName='continue_button',
        )
    if deviceManager.getDevice('catch_resp') is None:
        # initialise catch_resp
        catch_resp = deviceManager.addDevice(
            deviceClass='keyboard',
            deviceName='catch_resp',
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
    #trigger_dict = {
    #"start/end": 255,
    #"context image presentation": 166,
    #"fixation cross": 94,
    #"question remember": 95,
    #"break_start": 81, 
    #"break_end": 82
    #}
    trigger_dict = {
    "start/end": 94,
    "context image presentation": 31,
    "fixation cross": 30,
    "question remember": 41,
    "break_start": 70,
    "break_end": 71,
    "catch_image": 35,
    "response": 128,
    "feedback": 50,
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
    
    # --- Initialize components for Routine "beginning_instruction" ---
    instruction_begin = visual.TextStim(win=win, name='instruction_begin',
        text=None,
        font=font_name,
        pos=(0, 0), draggable=False, height=font_size, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-1.0);
    continue_button = keyboard.Keyboard(deviceName='continue_button')
    
    # --- Initialize components for Routine "fixation" ---
    text_which_sequence = visual.TextStim(win=win, name='text_which_sequence',
        text=None,
        font='font_name',
        pos=(0, 0), draggable=False, height=font_size, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-1.0);
    
    # --- Initialize components for Routine "fix_cross" ---
    # Run 'Begin Experiment' code from set_longer_fixcross_when_button
    FEEDBACK_DUR = 0.3
    feedback_color = None
    fix_cross_before = visual.TextStim(win=win, name='fix_cross_before',
        text='+',
        font='font_name',
        pos=(0, 0), draggable=False, height=font_size, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-2.0);
    
    # --- Initialize components for Routine "context_img_presentation" ---
    image = visual.ImageStim(
        win=win,
        name='image', 
        image='default.png', mask=None, anchor='center',
        ori=1.0, pos=(0, 0), draggable=False, size=(0.35, 0.35),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-1.0)
    catch_resp = keyboard.Keyboard(deviceName='catch_resp')
    # Run 'Begin Experiment' code from catch_check
    n_catch_hits = 0
    n_catch_trials = 0
    n_false_alarms = 0
    
    RESPONSE_BUFFER = 1.0   # s added to the next fixation after any key press
    extra_fix = 0.0
    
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
    
    # --- Prepare to start Routine "beginning_instruction" ---
    # create an object to store info about Routine beginning_instruction
    beginning_instruction = data.Routine(
        name='beginning_instruction',
        components=[instruction_begin, continue_button],
    )
    beginning_instruction.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # Run 'Begin Routine' code from set_trigger_startexp
    
    trigNumber = trigger_dict["start/end"]
    
    
    # Run 'Begin Routine' code from set_instruction_begin
    if language == "german":
        instruction_begin.text = (
            "Sie sehen nun die Hintergrundbilder aus\n"
            "der Aufgabe noch einmal.\n"
            "Jedes Hintergrundbild wird 1,5 Sekunden\n"
            "lang gezeigt.\n"
            "Solange das Bild zu sehen ist, denken Sie bitte\n"
            "an die Bildsequenz, die zu diesem Hintergrundbild\n"
            " gehört.\n\n"
            "[Drücken Sie eine beliebige Taste, wenn Sie bereit sind.]"
        )
    elif language == "english":
        instruction_begin.text = (
            "You will now see the background images\n"
            "from the task again.\n"
            "Each background image is shown for 1.5 seconds.\n"
            "While the image is on screen, think of the\n"
            "image sequence that belongs to this background image.\n\n"
            "[Press any key when you are ready.]"
        )
    elif language == "french":
        instruction_begin.text = (
            "Vous allez revoir les images de fond\n"
            "de la tâche. \n"
            "Chaque image de fond est affichée pendant\n"
            "1.5 secondes.\n"
            "Tant que l’image est affichée, pensez\n"
            "à la séquence d’images\n"
            "associée à cette image de fond.\n\n"
            "[Appuyez sur une touche lorsque vous êtes prêt(e).]"
        )
    # create starting attributes for continue_button
    continue_button.keys = []
    continue_button.rt = []
    _continue_button_allKeys = []
    # allowedKeys looks like a variable, so make sure it exists locally
    if 'allowed_keys' in globals():
        allowed_keys = globals()['allowed_keys']
    # store start times for beginning_instruction
    beginning_instruction.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    beginning_instruction.tStart = globalClock.getTime(format='float')
    beginning_instruction.status = STARTED
    thisExp.addData('beginning_instruction.started', beginning_instruction.tStart)
    beginning_instruction.maxDuration = None
    # keep track of which components have finished
    beginning_instructionComponents = beginning_instruction.components
    for thisComponent in beginning_instruction.components:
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
    
    # --- Run Routine "beginning_instruction" ---
    beginning_instruction.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        # Run 'Each Frame' code from set_trigger_startexp
        if frameN == 0:
            bids.trigger(trigNumber, stim=instruction_begin, label="start_context_img_pres")
        
        
        # *instruction_begin* updates
        
        # if instruction_begin is starting this frame...
        if instruction_begin.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            instruction_begin.frameNStart = frameN  # exact frame index
            instruction_begin.tStart = t  # local t and not account for scr refresh
            instruction_begin.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(instruction_begin, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'instruction_begin.started')
            # update status
            instruction_begin.status = STARTED
            instruction_begin.setAutoDraw(True)
        
        # if instruction_begin is active this frame...
        if instruction_begin.status == STARTED:
            # update params
            pass
        # Run 'Each Frame' code from bids_instruc_01
        ## schedule bids trigger setting
        
        bids.schedule_onset(instruction_begin,
                                type_of_stimulus="instructions",
                                component_label="instruction_general_remembering")
        
        
        # *continue_button* updates
        waitOnFlip = False
        
        # if continue_button is starting this frame...
        if continue_button.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            continue_button.frameNStart = frameN  # exact frame index
            continue_button.tStart = t  # local t and not account for scr refresh
            continue_button.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(continue_button, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'continue_button.started')
            # update status
            continue_button.status = STARTED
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
            win.callOnFlip(continue_button.clock.reset)  # t=0 on next screen flip
            win.callOnFlip(continue_button.clearEvents, eventType='keyboard')  # clear events on next screen flip
        if continue_button.status == STARTED and not waitOnFlip:
            theseKeys = continue_button.getKeys(keyList=list(allowed_keys), ignoreKeys=["escape"], waitRelease=True)
            _continue_button_allKeys.extend(theseKeys)
            if len(_continue_button_allKeys):
                continue_button.keys = _continue_button_allKeys[-1].name  # just the last key pressed
                continue_button.rt = _continue_button_allKeys[-1].rt
                continue_button.duration = _continue_button_allKeys[-1].duration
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
                currentRoutine=beginning_instruction,
            )
            # skip the frame we paused on
            continue
        
        # check if all components have finished
        if not continueRoutine:  # a component has requested a forced-end of Routine
            beginning_instruction.forceEnded = routineForceEnded = True
            break
        continueRoutine = False  # will revert to True if at least one component still running
        for thisComponent in beginning_instruction.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "beginning_instruction" ---
    for thisComponent in beginning_instruction.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for beginning_instruction
    beginning_instruction.tStop = globalClock.getTime(format='float')
    beginning_instruction.tStopRefresh = tThisFlipGlobal
    thisExp.addData('beginning_instruction.stopped', beginning_instruction.tStop)
    # Run 'End Routine' code from bids_instruc_01
    # log offset at last frame of routine
    
    bids.mark_offset(instruction_begin)
    
    # check responses
    if continue_button.keys in ['', [], None]:  # No response was made
        continue_button.keys = None
    thisExp.addData('continue_button.keys',continue_button.keys)
    if continue_button.keys != None:  # we had a response
        thisExp.addData('continue_button.rt', continue_button.rt)
        thisExp.addData('continue_button.duration', continue_button.duration)
    thisExp.nextEntry()
    # the Routine "beginning_instruction" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    
    # --- Prepare to start Routine "fixation" ---
    # create an object to store info about Routine fixation
    fixation = data.Routine(
        name='fixation',
        components=[text_which_sequence],
    )
    fixation.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # Run 'Begin Routine' code from set_trigger_text_which_sequence
    
    trig_question = trigger_dict["question remember"]
    # Run 'Begin Routine' code from set_text_question_sequence
    if language == "english":
        text_which_sequence.text = "Think about the associated image sequence!"
    elif language == "german":
        text_which_sequence.text = "Denken Sie an die zugehörige Bildsequenz!"
    elif language == "french":
        text_which_sequence.text = "Pensez à la séquence d’images associée !"
    # store start times for fixation
    fixation.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    fixation.tStart = globalClock.getTime(format='float')
    fixation.status = STARTED
    thisExp.addData('fixation.started', fixation.tStart)
    fixation.maxDuration = None
    # keep track of which components have finished
    fixationComponents = fixation.components
    for thisComponent in fixation.components:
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
    
    # --- Run Routine "fixation" ---
    fixation.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine and routineTimer.getTime() < 1.5:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        # Run 'Each Frame' code from set_trigger_text_which_sequence
        if frameN == 0:
            bids.trigger(trig_question, stim=text_which_sequence, label="prompt_question")
        
        
        # *text_which_sequence* updates
        
        # if text_which_sequence is starting this frame...
        if text_which_sequence.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            text_which_sequence.frameNStart = frameN  # exact frame index
            text_which_sequence.tStart = t  # local t and not account for scr refresh
            text_which_sequence.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(text_which_sequence, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'text_which_sequence.started')
            # update status
            text_which_sequence.status = STARTED
            text_which_sequence.setAutoDraw(True)
        
        # if text_which_sequence is active this frame...
        if text_which_sequence.status == STARTED:
            # update params
            pass
        
        # if text_which_sequence is stopping this frame...
        if text_which_sequence.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > text_which_sequence.tStartRefresh + 1.5-frameTolerance:
                # keep track of stop time/frame for later
                text_which_sequence.tStop = t  # not accounting for scr refresh
                text_which_sequence.tStopRefresh = tThisFlipGlobal  # on global time
                text_which_sequence.frameNStop = frameN  # exact frame index
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'text_which_sequence.stopped')
                # update status
                text_which_sequence.status = FINISHED
                text_which_sequence.setAutoDraw(False)
        # Run 'Each Frame' code from bids_text_which_sequence
        
        
        bids.schedule_onset(text_which_sequence,
                                type_of_stimulus="prompt",
                                component_label="prompt_remember_sequence")
        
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
                currentRoutine=fixation,
            )
            # skip the frame we paused on
            continue
        
        # check if all components have finished
        if not continueRoutine:  # a component has requested a forced-end of Routine
            fixation.forceEnded = routineForceEnded = True
            break
        continueRoutine = False  # will revert to True if at least one component still running
        for thisComponent in fixation.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "fixation" ---
    for thisComponent in fixation.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for fixation
    fixation.tStop = globalClock.getTime(format='float')
    fixation.tStopRefresh = tThisFlipGlobal
    thisExp.addData('fixation.stopped', fixation.tStop)
    # Run 'End Routine' code from bids_text_which_sequence
    
    bids.mark_offset(text_which_sequence)
    # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
    if fixation.maxDurationReached:
        routineTimer.addTime(-fixation.maxDuration)
    elif fixation.forceEnded:
        routineTimer.reset()
    else:
        routineTimer.addTime(-1.500000)
    thisExp.nextEntry()
    
    # set up handler to look after randomisation of conditions etc
    trials_presentation = data.TrialHandler2(
        name='trials_presentation',
        nReps=1.0, 
        method='sequential', 
        extraInfo=expInfo, 
        originPath=-1, 
        trialList=data.importConditions(f"sequences/context_localizer_{ppt_id}.xlsx"), 
        seed=None, 
    )
    thisExp.addLoop(trials_presentation)  # add the loop to the experiment
    thisTrials_presentation = trials_presentation.trialList[0]  # so we can initialise stimuli with some values
    # abbreviate parameter names if possible (e.g. rgb = thisTrials_presentation.rgb)
    if thisTrials_presentation != None:
        for paramName in thisTrials_presentation:
            globals()[paramName] = thisTrials_presentation[paramName]
    if thisSession is not None:
        # if running in a Session with a Liaison client, send data up to now
        thisSession.sendExperimentData()
    
    for thisTrials_presentation in trials_presentation:
        trials_presentation.status = STARTED
        if hasattr(thisTrials_presentation, 'status'):
            thisTrials_presentation.status = STARTED
        currentLoop = trials_presentation
        thisExp.timestampOnFlip(win, 'thisRow.t', format=globalClock.format)
        if thisSession is not None:
            # if running in a Session with a Liaison client, send data up to now
            thisSession.sendExperimentData()
        # abbreviate parameter names if possible (e.g. rgb = thisTrials_presentation.rgb)
        if thisTrials_presentation != None:
            for paramName in thisTrials_presentation:
                globals()[paramName] = thisTrials_presentation[paramName]
        
        # --- Prepare to start Routine "fix_cross" ---
        # create an object to store info about Routine fix_cross
        fix_cross = data.Routine(
            name='fix_cross',
            components=[fix_cross_before],
        )
        fix_cross.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        # Run 'Begin Routine' code from set_trigger_fix_cross_3
        
        trig_fix = trigger_dict["fixation cross"]
        # Run 'Begin Routine' code from set_longer_fixcross_when_button
        this_fix_dur = fix_cross_duration + extra_fix
        extra_fix = 0.0
        this_feedback = feedback_color
        feedback_color = None
        fix_cross_before.color = this_feedback if this_feedback else 'white'
        feedback_done = this_feedback is None
        # store start times for fix_cross
        fix_cross.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        fix_cross.tStart = globalClock.getTime(format='float')
        fix_cross.status = STARTED
        thisExp.addData('fix_cross.started', fix_cross.tStart)
        fix_cross.maxDuration = None
        # keep track of which components have finished
        fix_crossComponents = fix_cross.components
        for thisComponent in fix_cross.components:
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
        
        # --- Run Routine "fix_cross" ---
        fix_cross.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine:
            # if trial has changed, end Routine now
            if hasattr(thisTrials_presentation, 'status') and thisTrials_presentation.status == STOPPING:
                continueRoutine = False
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            # Run 'Each Frame' code from set_trigger_fix_cross_3
            if frameN == 0:
                if this_feedback:
                    bids.trigger(trigger_dict["feedback"], stim=fix_cross_before, label=f"feedback_{this_feedback}")
                else:
                    bids.trigger(trig_fix, stim=fix_cross_before, label="fixcross")
            # Run 'Each Frame' code from set_longer_fixcross_when_button
            if not feedback_done and t >= FEEDBACK_DUR:
                fix_cross_before.color = 'white'
                feedback_done = True
            
            # *fix_cross_before* updates
            
            # if fix_cross_before is starting this frame...
            if fix_cross_before.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                fix_cross_before.frameNStart = frameN  # exact frame index
                fix_cross_before.tStart = t  # local t and not account for scr refresh
                fix_cross_before.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(fix_cross_before, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'fix_cross_before.started')
                # update status
                fix_cross_before.status = STARTED
                fix_cross_before.setAutoDraw(True)
            
            # if fix_cross_before is active this frame...
            if fix_cross_before.status == STARTED:
                # update params
                pass
            
            # if fix_cross_before is stopping this frame...
            if fix_cross_before.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > fix_cross_before.tStartRefresh + this_fix_dur-frameTolerance:
                    # keep track of stop time/frame for later
                    fix_cross_before.tStop = t  # not accounting for scr refresh
                    fix_cross_before.tStopRefresh = tThisFlipGlobal  # on global time
                    fix_cross_before.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'fix_cross_before.stopped')
                    # update status
                    fix_cross_before.status = FINISHED
                    fix_cross_before.setAutoDraw(False)
            # Run 'Each Frame' code from bids_fix_cross
            
            
            bids.schedule_onset(fix_cross_before,
                                    type_of_stimulus="fix_cross",
                                    component_label="fix_cross_trial_start",
            trial_num = trials_presentation.thisN)
            
            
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
                    currentRoutine=fix_cross,
                )
                # skip the frame we paused on
                continue
            
            # check if all components have finished
            if not continueRoutine:  # a component has requested a forced-end of Routine
                fix_cross.forceEnded = routineForceEnded = True
                break
            continueRoutine = False  # will revert to True if at least one component still running
            for thisComponent in fix_cross.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "fix_cross" ---
        for thisComponent in fix_cross.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for fix_cross
        fix_cross.tStop = globalClock.getTime(format='float')
        fix_cross.tStopRefresh = tThisFlipGlobal
        thisExp.addData('fix_cross.stopped', fix_cross.tStop)
        # Run 'End Routine' code from bids_fix_cross
        
        bids.mark_offset(fix_cross_before)
        # the Routine "fix_cross" was not non-slip safe, so reset the non-slip timer
        routineTimer.reset()
        
        # --- Prepare to start Routine "context_img_presentation" ---
        # create an object to store info about Routine context_img_presentation
        context_img_presentation = data.Routine(
            name='context_img_presentation',
            components=[image, catch_resp],
        )
        context_img_presentation.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        image.setOri(180 if int(is_catch) == 1 else 0)
        image.setImage(image_file_context)
        # create starting attributes for catch_resp
        catch_resp.keys = []
        catch_resp.rt = []
        _catch_resp_allKeys = []
        # allowedKeys looks like a variable, so make sure it exists locally
        if 'up_key' in globals():
            up_key = globals()['up_key']
        # Run 'Begin Routine' code from catch_check
        catch_resp_trigger_sent = False
        
        
        # store start times for context_img_presentation
        context_img_presentation.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        context_img_presentation.tStart = globalClock.getTime(format='float')
        context_img_presentation.status = STARTED
        thisExp.addData('context_img_presentation.started', context_img_presentation.tStart)
        context_img_presentation.maxDuration = None
        # keep track of which components have finished
        context_img_presentationComponents = context_img_presentation.components
        for thisComponent in context_img_presentation.components:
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
        
        # --- Run Routine "context_img_presentation" ---
        context_img_presentation.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine and routineTimer.getTime() < 2.0:
            # if trial has changed, end Routine now
            if hasattr(thisTrials_presentation, 'status') and thisTrials_presentation.status == STOPPING:
                continueRoutine = False
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            # Run 'Each Frame' code from set_trigger_image
            if frameN == 0:
                img_trig = int(catch_trigger) if int(is_catch) == 1 else int(image_seq_trigger)
                bids.trigger(img_trig, stim=image, label="context_img_catch" if int(is_catch) == 1 else "context_img")
            
            # *image* updates
            
            # if image is starting this frame...
            if image.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                image.frameNStart = frameN  # exact frame index
                image.tStart = t  # local t and not account for scr refresh
                image.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(image, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'image.started')
                # update status
                image.status = STARTED
                image.setAutoDraw(True)
            
            # if image is active this frame...
            if image.status == STARTED:
                # update params
                pass
            
            # if image is stopping this frame...
            if image.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > image.tStartRefresh + 2-frameTolerance:
                    # keep track of stop time/frame for later
                    image.tStop = t  # not accounting for scr refresh
                    image.tStopRefresh = tThisFlipGlobal  # on global time
                    image.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'image.stopped')
                    # update status
                    image.status = FINISHED
                    image.setAutoDraw(False)
            # Run 'Each Frame' code from bids_image
            
            
            bids.schedule_onset(image,
                                    type_of_stimulus="image",
                                    component_label="image_context_remember",
            trial_num = trials_presentation.thisN)
            
            
            # *catch_resp* updates
            waitOnFlip = False
            
            # if catch_resp is starting this frame...
            if catch_resp.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                catch_resp.frameNStart = frameN  # exact frame index
                catch_resp.tStart = t  # local t and not account for scr refresh
                catch_resp.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(catch_resp, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'catch_resp.started')
                # update status
                catch_resp.status = STARTED
                # allowed keys looks like a variable named `up_key`
                if not type(up_key) in [list, tuple, np.ndarray]:
                    if not isinstance(up_key, str):
                        up_key = str(up_key)
                    elif not ',' in up_key:
                        up_key = (up_key,)
                    else:
                        up_key = eval(up_key)
                # keyboard checking is just starting
                waitOnFlip = True
                win.callOnFlip(catch_resp.clock.reset)  # t=0 on next screen flip
                win.callOnFlip(catch_resp.clearEvents, eventType='keyboard')  # clear events on next screen flip
            
            # if catch_resp is stopping this frame...
            if catch_resp.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > catch_resp.tStartRefresh + 2-frameTolerance:
                    # keep track of stop time/frame for later
                    catch_resp.tStop = t  # not accounting for scr refresh
                    catch_resp.tStopRefresh = tThisFlipGlobal  # on global time
                    catch_resp.frameNStop = frameN  # exact frame index
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'catch_resp.stopped')
                    # update status
                    catch_resp.status = FINISHED
                    catch_resp.status = FINISHED
            if catch_resp.status == STARTED and not waitOnFlip:
                theseKeys = catch_resp.getKeys(keyList=list(up_key), ignoreKeys=["escape"], waitRelease=True)
                _catch_resp_allKeys.extend(theseKeys)
                if len(_catch_resp_allKeys):
                    catch_resp.keys = _catch_resp_allKeys[-1].name  # just the last key pressed
                    catch_resp.rt = _catch_resp_allKeys[-1].rt
                    catch_resp.duration = _catch_resp_allKeys[-1].duration
            # Run 'Each Frame' code from catch_check
            if catch_resp.keys and not catch_resp_trigger_sent:
                bids.trigger(trigger_dict["response"], on_flip=False)   # 128
                catch_resp_trigger_sent = True
            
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
                    currentRoutine=context_img_presentation,
                )
                # skip the frame we paused on
                continue
            
            # check if all components have finished
            if not continueRoutine:  # a component has requested a forced-end of Routine
                context_img_presentation.forceEnded = routineForceEnded = True
                break
            continueRoutine = False  # will revert to True if at least one component still running
            for thisComponent in context_img_presentation.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "context_img_presentation" ---
        for thisComponent in context_img_presentation.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for context_img_presentation
        context_img_presentation.tStop = globalClock.getTime(format='float')
        context_img_presentation.tStopRefresh = tThisFlipGlobal
        thisExp.addData('context_img_presentation.stopped', context_img_presentation.tStop)
        # Run 'End Routine' code from bids_image
        
        bids.mark_offset(image)
        # check responses
        if catch_resp.keys in ['', [], None]:  # No response was made
            catch_resp.keys = None
        trials_presentation.addData('catch_resp.keys',catch_resp.keys)
        if catch_resp.keys != None:  # we had a response
            trials_presentation.addData('catch_resp.rt', catch_resp.rt)
            trials_presentation.addData('catch_resp.duration', catch_resp.duration)
        # Run 'End Routine' code from catch_check
        pressed = bool(catch_resp.keys)
        is_catch_trial = int(is_catch) == 1
        if is_catch_trial:
            catch_outcome = "hit" if pressed else "miss"
        else:
            catch_outcome = "false_alarm" if pressed else "correct_rejection"
        
        thisExp.addData('catch_outcome', catch_outcome)
        thisExp.addData('catch_rt', catch_resp.rt if pressed else None)
        
        if pressed:
            bids.add_instant("catch_resp",
                             trial_num=int(loc_trial) - 1,
                             response=1,
                             response_time=catch_resp.rt,
                             response_meaning=catch_outcome,
                             expected_response=int(is_catch_trial),
                             correct=int(is_catch_trial),
                             component_label="catch_response")
        
        n_catch_hits += int(catch_outcome == "hit")
        n_catch_trials += int(is_catch_trial)
        n_false_alarms += int(catch_outcome == "false_alarm")
        
        # extra fix cross
        extra_fix = RESPONSE_BUFFER if pressed else 0.0
        
        if pressed:
            feedback_color = 'green' if catch_outcome == "hit" else 'red'
        else:
            feedback_color = None
        # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
        if context_img_presentation.maxDurationReached:
            routineTimer.addTime(-context_img_presentation.maxDuration)
        elif context_img_presentation.forceEnded:
            routineTimer.reset()
        else:
            routineTimer.addTime(-2.000000)
        # mark thisTrials_presentation as finished
        if hasattr(thisTrials_presentation, 'status'):
            thisTrials_presentation.status = FINISHED
        # if awaiting a pause, pause now
        if trials_presentation.status == PAUSED:
            thisExp.status = PAUSED
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[globalClock], 
            )
            # once done pausing, restore running status
            trials_presentation.status = STARTED
        thisExp.nextEntry()
        
    # completed 1.0 repeats of 'trials_presentation'
    trials_presentation.status = FINISHED
    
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
    # Run 'Begin Routine' code from bids_instruc_7
    print(f"\nCatch trials: {n_catch_hits}/{n_catch_trials} hits, {n_false_alarms} false alarms\n")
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
            bids.trigger(end_trig, stim=instruction_part7, label="end_context_img_pres")
        
        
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
