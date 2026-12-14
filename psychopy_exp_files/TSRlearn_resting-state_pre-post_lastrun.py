#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
This experiment was created using PsychoPy3 Experiment Builder (v2025.1.1),
    on Dezember 13, 2026, at 13:47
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

# Run 'Before Experiment' code from exp_settings


# response - key mapping
left_key = 'g'
right_key = 'b'
center_key = 'r'
down_key = 'y'

possible_keys = [left_key, right_key, center_key, down_key]

# language for instruction
language = 'german' # 'english', 'french' or 'german' 

font_name = "Sans Sherif"

rest_dur = 60*4
# --- Setup global variables (available in all functions) ---
# create a device manager to handle hardware (keyboards, mice, mirophones, speakers, etc.)
deviceManager = hardware.DeviceManager()
# ensure that relative paths start from the same directory as this script
_thisDir = os.path.dirname(os.path.abspath(__file__))
# store info about the experiment session
psychopyVersion = '2025.1.1'
expName = 'TSRlearn_resting-state_pre-post'  # from the Builder filename that created this script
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
        originPath='C:\\sync_folder\\TSRlearn-task\\psychopy_exp_files\\TSRlearn_resting-state_pre-post_lastrun.py',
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
    if deviceManager.getDevice('continue_button_2') is None:
        # initialise continue_button_2
        continue_button_2 = deviceManager.addDevice(
            deviceClass='keyboard',
            deviceName='continue_button_2',
        )
    # create speaker 'sound_end_rest_2'
    deviceManager.addDevice(
        deviceName='sound_end_rest_2',
        deviceClass='psychopy.hardware.speaker.SpeakerDevice',
        index='5.0',
        resample='True',
        latencyClass=1,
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
    meg_triggers.enable_printing()     
    # Run 'Begin Experiment' code from exp_settings
    
    
    
    # Run 'Begin Experiment' code from bids_logging_functions
    # --- BIDS event logger with trigger logging ---
    # Drop-in replacement for the 'Begin Experiment' code of `bids_logging_functions`.
    #
    # Time base: everything is globalClock, the same clock win.getFutureFlipTime()
    # uses, so tStartRefresh and trigger timestamps are directly comparable.
    # Onsets are expressed relative to t0 (logger creation), so they start near 0.
    
    from pathlib import Path
    import csv
    import atexit
    
    import numpy as np
    
    # NOTE: do NOT import STARTED / FINISHED / core here.
    # Builder pastes this block inside run(), so an import would make those names
    # local to run() and break `thisExp.status = STARTED` at the top of the
    # function (UnboundLocalError). They are already available module-level.
    
    
    class BIDSLogger:
        def __init__(self, win, clock, default_cols=None,
                     send_fn=None, log_trigger_rows=True):
            """
            win              : the PsychoPy window (needed for callOnFlip)
            clock            : globalClock - MUST be the same clock the window uses
            send_fn          : the actual trigger function, e.g. meg_triggers.send_trigger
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
                raise ValueError("BIDSLogger needs the clock used by the window "
                                 "(globalClock), otherwise onsets and triggers "
                                 "end up on different time bases.")
            self.t0 = self.now()
    
            self.col_order = [
                "subject", "block_num", "trial_num",
                "component_label", "onset", "duration",
                "type_of_stimulus", "concept_label",
                "concept_examplar",
                "trigger_value", "trigger_onset", "trigger_delay",
                "response_time", "press_onset_est", "response",
                "expected_response", "wrd_img_match",
                "correct",
            ]
    
        # ------------------------------------------------------------ timing --
        def now(self):
            """
            Current time on the SAME clock as tStartRefresh.
    
            tStartRefresh comes from win.getFutureFlipTime(clock=None), which
            returns times on logging.defaultClock - and run() sets that to
            globalClock. Using core.getTime() here instead would be offset by the
            gap between PsychoPy import and globalClock creation (dialog + window
            setup), which can be tens of seconds.
    
            format='float' is required because globalClock is created with an ISO
            strftime format, so a bare getTime() returns a string.
            """
            return float(self.clock.getTime(format='float'))
    
        def _rel(self, t):
            """Convert absolute time to onset relative to experiment start."""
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
    
                # a trigger for this stim may have fired before the row existed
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
                # stim never finished cleanly (e.g. routine force-ended):
                # drop it from active so the next trial can reopen it
                self.active.pop(stim, None)
    
        def close_trial(self):
            """
            Call in the End Routine of the last routine of each trial (ITI).
    
            Some components never reach FINISHED - e.g. spoken_word, when the
            routine is ended by the feedback logic before the audio has played
            out. Without this, they stay in `active` forever and every later
            schedule_onset() for them is silently skipped.
            """
            t_now = self.now()
            for stim, idx in list(self.active.items()):
                if np.isnan(self.rows[idx].get("duration", np.nan)):
                    # component was cut short: mark duration up to now, and flag it
                    self.rows[idx]["duration"] = self._rel(t_now) - self.rows[idx]["onset"]
                    self.rows[idx]["truncated"] = 1
            self.active.clear()
            # a trigger queued for a stim whose row never appeared would otherwise
            # be back-filled onto the *next* trial's row
            self.pending.clear()
    
        def add_instant(self, trial_type, onset=None, **extra_cols):
            """
            One-shot event with no duration, e.g. a button press.
    
            onset : absolute time on self.clock. Pass this for anything logged
                    later than it happened - a response logged in End Routine
                    should use key_resp.tStartRefresh + key_resp.rt, not the
                    time End Routine happens to run.
            """
            t = self.now() if onset is None else float(onset)
            row = {"onset": self._rel(t), "duration": 0.0,
                   "type_of_stimulus": trial_type}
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
                t = self.now()                    # timestamp before the send
                if self.send_fn is not None:
                    self.send_fn(value)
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
                    # row not created yet -> back-fill on the next schedule_onset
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
            """Quick console summary of stimulus-to-trigger delays, per label."""
            from collections import defaultdict
            by_label = defaultdict(list)
            for r in self.rows:
                if r.get("trigger_delay") is not None and r.get("type_of_stimulus") != "trigger":
                    by_label[r.get("component_label", "?")].append(r["trigger_delay"] * 1000)
            lines = []
            for lab, d in sorted(by_label.items()):
                d = np.asarray(d)
                lines.append(f"{lab:>24s}  n={len(d):4d}  "
                             f"median={np.median(d):6.2f} ms  "
                             f"IQR=[{np.percentile(d,25):.2f}, {np.percentile(d,75):.2f}]  "
                             f"max={d.max():6.2f}")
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
    # Run 'Begin Experiment' code from set_trigger_numbers
    
    # define which trigger numbers to send
    #trigger_numbers_dict = {
    #"start/end": 255,
    #"rest state start": 160,
    #"rest state end": 161,
    #}
    
    trigger_numbers_dict = {
    "start/end": 91,
    "rest state start": 80,
    "rest state end": 81,
    }
    
    # --- Initialize components for Routine "instruction_part1" ---
    instruction_rest_start = visual.TextStim(win=win, name='instruction_rest_start',
        text=None,
        font=font_name,
        pos=(0, 0), draggable=False, height=0.025, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    continue_button = keyboard.Keyboard(deviceName='continue_button')
    
    # --- Initialize components for Routine "instruction_start" ---
    instruction_rest2 = visual.TextStim(win=win, name='instruction_rest2',
        text=None,
        font=font_name,
        pos=(0, 0), draggable=False, height=0.025, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    continue_button_2 = keyboard.Keyboard(deviceName='continue_button_2')
    
    # --- Initialize components for Routine "resting_state" ---
    fix_cross_break = visual.TextStim(win=win, name='fix_cross_break',
        text='+',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    sound_end_rest_2 = sound.Sound(
        'A', 
        secs=0.5, 
        stereo=True, 
        hamming=True, 
        speaker='sound_end_rest_2',    name='sound_end_rest_2'
    )
    sound_end_rest_2.setVolume(1.0)
    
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
    # Run 'Begin Routine' code from bids_logging_functions
    # ---- Create the logger once ----
    #bids = BIDSLogger(
        #win=win,
        #clock=globalClock,
        #default_cols=dict(
            #subject=expInfo.get("participant")
        #)
    #)
    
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
    
    # Run 'Begin Routine' code from set_trigger_startexp
    
    #send_trigger(value=trigger_numbers_dict["start/end"])
    bids.trigger(trigger_numbers_dict["start/end"], label="exp_start", on_flip=False)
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
    
    # --- Prepare to start Routine "instruction_part1" ---
    # create an object to store info about Routine instruction_part1
    instruction_part1 = data.Routine(
        name='instruction_part1',
        components=[instruction_rest_start, continue_button],
    )
    instruction_part1.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # Run 'Begin Routine' code from set_instruction_rest_start_text
    if language == "german": 
        instruction_rest_start.text = (
          "Es folgt eine 5-minütige Ruhephase.\n"
        "Wir möchten messen, wie Ihr Gehirn arbeitet,\n"
        "wenn Sie gerade keine Aufgabe bearbeiten.\n"
        "Diese Ruhephasen sind für unsere Studie sehr wichtig.\n"
        "Bitte bleiben Sie dabei wach und halten Sie Kopf und Körper\n"
        "möglichst still.\n"
        "\n"
        "[Drücken Sie eine beliebige Taste, um fortzufahren.]"
        )
        
    if language == "english": 
        instruction_rest_start.text = (
                "A 5-minute rest period will follow.\n"
        "We would like to measure how your brain works\n"
        "when you are not doing a task.\n"
        "These rest periods are very important for our study.\n"
        "Please stay awake and keep your head and body\n"
        "as still as possible.\n"
        "\n"
        "[Press any key to continue.]"
        )
    
    # create starting attributes for continue_button
    continue_button.keys = []
    continue_button.rt = []
    _continue_button_allKeys = []
    # allowedKeys looks like a variable, so make sure it exists locally
    if 'possible_keys' in globals():
        possible_keys = globals()['possible_keys']
    # store start times for instruction_part1
    instruction_part1.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    instruction_part1.tStart = globalClock.getTime(format='float')
    instruction_part1.status = STARTED
    thisExp.addData('instruction_part1.started', instruction_part1.tStart)
    instruction_part1.maxDuration = None
    # keep track of which components have finished
    instruction_part1Components = instruction_part1.components
    for thisComponent in instruction_part1.components:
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
    
    # --- Run Routine "instruction_part1" ---
    instruction_part1.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *instruction_rest_start* updates
        
        # if instruction_rest_start is starting this frame...
        if instruction_rest_start.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            instruction_rest_start.frameNStart = frameN  # exact frame index
            instruction_rest_start.tStart = t  # local t and not account for scr refresh
            instruction_rest_start.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(instruction_rest_start, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'instruction_rest_start.started')
            # update status
            instruction_rest_start.status = STARTED
            instruction_rest_start.setAutoDraw(True)
        
        # if instruction_rest_start is active this frame...
        if instruction_rest_start.status == STARTED:
            # update params
            pass
        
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
            # allowed keys looks like a variable named `possible_keys`
            if not type(possible_keys) in [list, tuple, np.ndarray]:
                if not isinstance(possible_keys, str):
                    possible_keys = str(possible_keys)
                elif not ',' in possible_keys:
                    possible_keys = (possible_keys,)
                else:
                    possible_keys = eval(possible_keys)
            # keyboard checking is just starting
            waitOnFlip = True
            win.callOnFlip(continue_button.clock.reset)  # t=0 on next screen flip
            win.callOnFlip(continue_button.clearEvents, eventType='keyboard')  # clear events on next screen flip
        if continue_button.status == STARTED and not waitOnFlip:
            theseKeys = continue_button.getKeys(keyList=list(possible_keys), ignoreKeys=["escape"], waitRelease=False)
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
                currentRoutine=instruction_part1,
            )
            # skip the frame we paused on
            continue
        
        # check if all components have finished
        if not continueRoutine:  # a component has requested a forced-end of Routine
            instruction_part1.forceEnded = routineForceEnded = True
            break
        continueRoutine = False  # will revert to True if at least one component still running
        for thisComponent in instruction_part1.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "instruction_part1" ---
    for thisComponent in instruction_part1.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for instruction_part1
    instruction_part1.tStop = globalClock.getTime(format='float')
    instruction_part1.tStopRefresh = tThisFlipGlobal
    thisExp.addData('instruction_part1.stopped', instruction_part1.tStop)
    # check responses
    if continue_button.keys in ['', [], None]:  # No response was made
        continue_button.keys = None
    thisExp.addData('continue_button.keys',continue_button.keys)
    if continue_button.keys != None:  # we had a response
        thisExp.addData('continue_button.rt', continue_button.rt)
        thisExp.addData('continue_button.duration', continue_button.duration)
    thisExp.nextEntry()
    # the Routine "instruction_part1" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    
    # --- Prepare to start Routine "instruction_start" ---
    # create an object to store info about Routine instruction_start
    instruction_start = data.Routine(
        name='instruction_start',
        components=[instruction_rest2, continue_button_2],
    )
    instruction_start.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # Run 'Begin Routine' code from set_instruction_rest2_text
    if language == "german": 
        instruction_rest2.text = (
             "Drücken Sie eine beliebige Taste und schließen Sie dann die Augen.\n"
        "Lassen Sie Ihre Gedanken frei schweifen.\n"
        "\n"
        "Sie werden einen Ton hören, wenn die 5 Minuten vorbei sind.\n"
        "Dann öffnen Sie bitte Ihre Augen wieder."
        "\n"
        "[Drücken Sie eine beliebige Taste, um die Ruhephase zu beginnen.]"
        )
        
    if language == "english": 
            instruction_rest2.text = (
            "Press any key, then close your eyes.\n"
        "Let your thoughts wander freely.\n"
        "\n"
        "You will hear a sound when the 5 minutes are over.\n"
        "Then you can open your eyes again."
        "\n"
        "[Press any key to begin the rest period.]"
        )
    
    # create starting attributes for continue_button_2
    continue_button_2.keys = []
    continue_button_2.rt = []
    _continue_button_2_allKeys = []
    # allowedKeys looks like a variable, so make sure it exists locally
    if 'possible_keys' in globals():
        possible_keys = globals()['possible_keys']
    # store start times for instruction_start
    instruction_start.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    instruction_start.tStart = globalClock.getTime(format='float')
    instruction_start.status = STARTED
    thisExp.addData('instruction_start.started', instruction_start.tStart)
    instruction_start.maxDuration = None
    # keep track of which components have finished
    instruction_startComponents = instruction_start.components
    for thisComponent in instruction_start.components:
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
    
    # --- Run Routine "instruction_start" ---
    instruction_start.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *instruction_rest2* updates
        
        # if instruction_rest2 is starting this frame...
        if instruction_rest2.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            instruction_rest2.frameNStart = frameN  # exact frame index
            instruction_rest2.tStart = t  # local t and not account for scr refresh
            instruction_rest2.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(instruction_rest2, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'instruction_rest2.started')
            # update status
            instruction_rest2.status = STARTED
            instruction_rest2.setAutoDraw(True)
        
        # if instruction_rest2 is active this frame...
        if instruction_rest2.status == STARTED:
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
            # allowed keys looks like a variable named `possible_keys`
            if not type(possible_keys) in [list, tuple, np.ndarray]:
                if not isinstance(possible_keys, str):
                    possible_keys = str(possible_keys)
                elif not ',' in possible_keys:
                    possible_keys = (possible_keys,)
                else:
                    possible_keys = eval(possible_keys)
            # keyboard checking is just starting
            waitOnFlip = True
            win.callOnFlip(continue_button_2.clock.reset)  # t=0 on next screen flip
            win.callOnFlip(continue_button_2.clearEvents, eventType='keyboard')  # clear events on next screen flip
        if continue_button_2.status == STARTED and not waitOnFlip:
            theseKeys = continue_button_2.getKeys(keyList=list(possible_keys), ignoreKeys=["escape"], waitRelease=False)
            _continue_button_2_allKeys.extend(theseKeys)
            if len(_continue_button_2_allKeys):
                continue_button_2.keys = _continue_button_2_allKeys[-1].name  # just the last key pressed
                continue_button_2.rt = _continue_button_2_allKeys[-1].rt
                continue_button_2.duration = _continue_button_2_allKeys[-1].duration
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
                currentRoutine=instruction_start,
            )
            # skip the frame we paused on
            continue
        
        # check if all components have finished
        if not continueRoutine:  # a component has requested a forced-end of Routine
            instruction_start.forceEnded = routineForceEnded = True
            break
        continueRoutine = False  # will revert to True if at least one component still running
        for thisComponent in instruction_start.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "instruction_start" ---
    for thisComponent in instruction_start.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for instruction_start
    instruction_start.tStop = globalClock.getTime(format='float')
    instruction_start.tStopRefresh = tThisFlipGlobal
    thisExp.addData('instruction_start.stopped', instruction_start.tStop)
    # check responses
    if continue_button_2.keys in ['', [], None]:  # No response was made
        continue_button_2.keys = None
    thisExp.addData('continue_button_2.keys',continue_button_2.keys)
    if continue_button_2.keys != None:  # we had a response
        thisExp.addData('continue_button_2.rt', continue_button_2.rt)
        thisExp.addData('continue_button_2.duration', continue_button_2.duration)
    thisExp.nextEntry()
    # the Routine "instruction_start" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    
    # --- Prepare to start Routine "resting_state" ---
    # create an object to store info about Routine resting_state
    resting_state = data.Routine(
        name='resting_state',
        components=[fix_cross_break, sound_end_rest_2],
    )
    resting_state.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # Run 'Begin Routine' code from set_trigger_reststate
    bids.trigger(trigger_numbers_dict["rest state start"], label="rest_start", on_flip=False)
    sound_end_rest_2.setSound('A', secs=0.5, hamming=True)
    sound_end_rest_2.setVolume(1.0, log=False)
    sound_end_rest_2.seek(0)
    # store start times for resting_state
    resting_state.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    resting_state.tStart = globalClock.getTime(format='float')
    resting_state.status = STARTED
    thisExp.addData('resting_state.started', resting_state.tStart)
    resting_state.maxDuration = None
    # keep track of which components have finished
    resting_stateComponents = resting_state.components
    for thisComponent in resting_state.components:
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
    
    # --- Run Routine "resting_state" ---
    resting_state.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *fix_cross_break* updates
        
        # if fix_cross_break is starting this frame...
        if fix_cross_break.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            fix_cross_break.frameNStart = frameN  # exact frame index
            fix_cross_break.tStart = t  # local t and not account for scr refresh
            fix_cross_break.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(fix_cross_break, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'fix_cross_break.started')
            # update status
            fix_cross_break.status = STARTED
            fix_cross_break.setAutoDraw(True)
        
        # if fix_cross_break is active this frame...
        if fix_cross_break.status == STARTED:
            # update params
            pass
        
        # if fix_cross_break is stopping this frame...
        if fix_cross_break.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > fix_cross_break.tStartRefresh + rest_dur-frameTolerance:
                # keep track of stop time/frame for later
                fix_cross_break.tStop = t  # not accounting for scr refresh
                fix_cross_break.tStopRefresh = tThisFlipGlobal  # on global time
                fix_cross_break.frameNStop = frameN  # exact frame index
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'fix_cross_break.stopped')
                # update status
                fix_cross_break.status = FINISHED
                fix_cross_break.setAutoDraw(False)
        
        # *sound_end_rest_2* updates
        
        # if sound_end_rest_2 is starting this frame...
        if sound_end_rest_2.status == NOT_STARTED and tThisFlip >= rest_dur-frameTolerance:
            # keep track of start time/frame for later
            sound_end_rest_2.frameNStart = frameN  # exact frame index
            sound_end_rest_2.tStart = t  # local t and not account for scr refresh
            sound_end_rest_2.tStartRefresh = tThisFlipGlobal  # on global time
            # add timestamp to datafile
            thisExp.addData('sound_end_rest_2.started', tThisFlipGlobal)
            # update status
            sound_end_rest_2.status = STARTED
            sound_end_rest_2.play(when=win)  # sync with win flip
        
        # if sound_end_rest_2 is stopping this frame...
        if sound_end_rest_2.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > sound_end_rest_2.tStartRefresh + 0.5-frameTolerance or sound_end_rest_2.isFinished:
                # keep track of stop time/frame for later
                sound_end_rest_2.tStop = t  # not accounting for scr refresh
                sound_end_rest_2.tStopRefresh = tThisFlipGlobal  # on global time
                sound_end_rest_2.frameNStop = frameN  # exact frame index
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'sound_end_rest_2.stopped')
                # update status
                sound_end_rest_2.status = FINISHED
                sound_end_rest_2.stop()
        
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
                currentRoutine=resting_state,
            )
            # skip the frame we paused on
            continue
        
        # check if all components have finished
        if not continueRoutine:  # a component has requested a forced-end of Routine
            resting_state.forceEnded = routineForceEnded = True
            break
        continueRoutine = False  # will revert to True if at least one component still running
        for thisComponent in resting_state.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "resting_state" ---
    for thisComponent in resting_state.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for resting_state
    resting_state.tStop = globalClock.getTime(format='float')
    resting_state.tStopRefresh = tThisFlipGlobal
    thisExp.addData('resting_state.stopped', resting_state.tStop)
    # Run 'End Routine' code from set_trigger_reststate
    bids.trigger(trigger_numbers_dict["rest state end"], label="rest_end", on_flip=False)
    sound_end_rest_2.pause()  # ensure sound has stopped at end of Routine
    thisExp.nextEntry()
    # the Routine "resting_state" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    # Run 'End Experiment' code from set_trigger_endexp
    bids.trigger(trigger_numbers_dict["start/end"], label="exp_end", on_flip=False)
    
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
