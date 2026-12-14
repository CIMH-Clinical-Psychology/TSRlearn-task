#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
This experiment was created using PsychoPy3 Experiment Builder (v2025.2.4),
    on December 13, 2026, at 14:12
If you publish work using this script the most relevant publication is:

    Peirce J, Gray JR, Simpson S, MacAskill M, Höchenberger R, Sogo H, Kastman E, Lindeløv JK. (2019) 
        PsychoPy2: Experiments in behavior made easy Behav Res 51: 195. 
        https://doi.org/10.3758/s13428-018-01193-y

"""

import psychopy
psychopy.useVersion('2025')


# --- Import packages ---
from psychopy import locale_setup
from psychopy import prefs
from psychopy import plugins
plugins.activatePlugins()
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
psychopyVersion = '2025.2.4'
expName = 'TSRlearn_fast_sequences'  # from the Builder filename that created this script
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
        originPath='C:\\sync_folder\\TSRlearn-task\\psychopy_exp_files\\TSRlearn_fast_sequences.py',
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
    # update experiment info
    expInfo['date'] = data.getDateStr()
    expInfo['expName'] = expName
    expInfo['expVersion'] = expVersion
    expInfo['psychopyVersion'] = psychopyVersion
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
    
    fast_img_dur = 0.5 #0.134 # [s] # 7 frames 
    mask_dur = 0.034 # [s] # 2 frames
    fast_img_repetitions = 30
    
    mask_dur_short_sub = 0.05 # 3 frames 
    fast_img_dur_sub=  0.034 # 2 frames
    
    n_trials_per_version = 30   # rows used from each conditions file; None = all
    sub_yes_key = left_key      # old/new question: "in the sequence"
    sub_no_key = right_key      # old/new question: "not in the sequence"
    
    # Run 'Begin Experiment' code from set_trigger_numbers
    
    # define which trigger numbers to send
    #trigger_dict = {
    #"start/end": 255,
    #"mask presentation": 200,
    #"prompt_question": 150,
    #"prompt_response": 151,
    
    #"fixation cross ITI": 94,
    #"break_start": 81, 
    #"break_end": 82
    #}
    
    trigger_dict = {
    "start/end": 95,
    "mask presentation": 32,
    "prompt_question_vis": 33,
    
    "prompt_question_sub": 34,
    "prompt_response": 128,
    
    "fixation cross ITI": 30,
    "break_start": 70,
    "break_end": 71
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
    # Run 'Begin Experiment' code from load_stim_define_frames
    # subliminal sequence 
    target_contrast = 1 # contrast of the images (1.0 = original, 0 = background grey)
    mask_dur_end_sub = mask_dur_short_sub   # backward mask after image 5; 0 = no final mask
    
    # pool of 11 reusable stimuli: 5 x (mask, image), final mask
    #   index 0,2,4,6,8 = masks 1-5 | 1,3,5,7,9 = images 1-5 | 10 = final mask
    sub_pool = [visual.ImageStim(win, image=None, size=(0.25, 0.25), pos=(0, 0),
                                 interpolate=True, name=f'sub_stim_{i}')
                for i in range(11)]
    sub_img_idx = (1, 3, 5, 7, 9)
    
    def n_frames(dur_s):
        """Convert a duration in s to a whole number of frames (min. 1)."""
        return max(1, int(round(dur_s / frameDur)))
        
    ## visible sequence
    vis_contrast = 1.0                 # contrast of the visible images
    mask_dur_end_vis = mask_dur        # mask after image 5 = same length as the other masks
    
    # pool of 11 reusable stimuli: 5 x (mask, image), final mask
    #   index 0,2,4,6,8 = masks 1-5 | 1,3,5,7,9 = images 1-5 | 10 = final mask
    vis_pool = [visual.ImageStim(win, image=None, size=(0.25, 0.25), pos=(0, 0),
                                 interpolate=True, name=f'vis_stim_{i}')
                for i in range(11)]
    vis_img_idx = (1, 3, 5, 7, 9)
    
    
    
    # --- Initialize components for Routine "instruction_subliminal" ---
    instruction_subliminal_text = visual.TextStim(win=win, name='instruction_subliminal_text',
        text=None,
        font=font_name,
        pos=(0, 0), draggable=False, height=font_size, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-1.0);
    continue_button_2 = keyboard.Keyboard(deviceName='defaultKeyboard')
    
    # --- Initialize components for Routine "instruction_subliminal_02" ---
    instruction_subliminal_text_2 = visual.TextStim(win=win, name='instruction_subliminal_text_2',
        text=None,
        font=font_name,
        pos=(0, 0), draggable=False, height=font_size, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    continue_button_3 = keyboard.Keyboard(deviceName='defaultKeyboard')
    
    # --- Initialize components for Routine "fixation_subliminal" ---
    fix_cross_2 = visual.TextStim(win=win, name='fix_cross_2',
        text='+',
        font='font_name',
        pos=(0, 0), draggable=False, height=font_size, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-1.0);
    # Run 'Begin Experiment' code from bids_fix_cross_2
    fastseq_n_correct = 0
    fastseq_n_trials = 0
    
    # --- Initialize components for Routine "fast_seq_subliminal" ---
    seq_keepalive = visual.TextStim(win=win, name='seq_keepalive',
        text=None,
        font='Arial',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-1.0);
    
    # --- Initialize components for Routine "question_subliminal_seq" ---
    question_subliminal_text = visual.TextStim(win=win, name='question_subliminal_text',
        text=None,
        font='Arial',
        pos=(0, 0), draggable=False, height=0.03, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-1.0);
    key_resp = keyboard.Keyboard(deviceName='defaultKeyboard')
    image_quest_fastseq_2 = visual.ImageStim(
        win=win,
        name='image_quest_fastseq_2', 
        image='default.png', mask=None, anchor='center',
        ori=0.0, pos=(0, 0.15), draggable=False, size=(0.15, 0.15),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-4.0)
    sub_label_yes = visual.TextStim(win=win, name='sub_label_yes',
        text='',
        font=font_name,
        pos=(-0.1, -0.1), draggable=False, height=0.03, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-6.0);
    sub_label_no = visual.TextStim(win=win, name='sub_label_no',
        text='',
        font=font_name,
        pos=(0.1, -0.1), draggable=False, height=0.03, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-7.0);
    
    # --- Initialize components for Routine "fixation" ---
    fix_cross = visual.TextStim(win=win, name='fix_cross',
        text='+',
        font='font_name',
        pos=(0, 0), draggable=False, height=font_size, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-1.0);
    # Run 'Begin Experiment' code from bids_fix_cross
    fastseq_n_correct_vis = 0
    fastseq_n_trials_vis = 0
    
    # --- Initialize components for Routine "fast_seq_visible" ---
    vis_seq_keepalive = visual.TextStim(win=win, name='vis_seq_keepalive',
        text=None,
        font='Arial',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-1.0);
    
    # --- Initialize components for Routine "question_fastseq" ---
    question_fastseq_text = visual.TextStim(win=win, name='question_fastseq_text',
        text=None,
        font='Arial',
        pos=(0, 0), draggable=False, height=0.03, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-1.0);
    key_resp_2 = keyboard.Keyboard(deviceName='defaultKeyboard')
    image_quest_fastseq = visual.ImageStim(
        win=win,
        name='image_quest_fastseq', 
        image='default.png', mask=None, anchor='center',
        ori=0.0, pos=(0, 0.15), draggable=False, size=(0.15, 0.15),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-4.0)
    slider = visual.Slider(win=win, name='slider',
        startValue=3, size=(0.8, 0.03), pos=(0, -0.1), units=win.units,
        labels=(1,2,3,4,5), ticks=(1, 2, 3, 4, 5), granularity=1.0,
        style='slider', styleTweaks=(), opacity=None,
        labelColor='LightGray', markerColor='Black', lineColor='White', colorSpace='rgb',
        font='Noto Sans', labelHeight=0.04,
        flip=False, ori=0.0, depth=-7, readOnly=True)
    
    # --- Initialize components for Routine "end_instruction" ---
    instruction_part7 = visual.TextStim(win=win, name='instruction_part7',
        text=None,
        font='Arial',
        pos=(0, 0), draggable=False, height=0.03, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-2.0);
    # Run 'Begin Experiment' code from instruction_part7_text
    
    
    continue_button_8 = keyboard.Keyboard(deviceName='defaultKeyboard')
    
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
    if eyetracker is not None:
        eyetracker.enableEventReporting()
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
    # Run 'Begin Routine' code from set_ppt_id_import_condition
    ppt_id = f"{int(expInfo['participant']):02d}"
    
    fs_n_pairs = min(len(data.importConditions(f"sequences/fastseq_subliminal_{ppt_id}.xlsx")),
                     len(data.importConditions(f"sequences/fastseq_visible_{ppt_id}.xlsx")))
    if n_trials_per_version is not None:
        fs_n_pairs = min(fs_n_pairs, n_trials_per_version)
    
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
    thisExp.currentRoutine = exp_settings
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
        
        # has a Component requested the Routine to end?
        if not continueRoutine:
            exp_settings.forceEnded = routineForceEnded = True
        # has the Routine been forcibly ended?
        if exp_settings.forceEnded or routineForceEnded:
            break
        # has every Component finished?
        continueRoutine = False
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
    
    # --- Prepare to start Routine "instruction_subliminal" ---
    # create an object to store info about Routine instruction_subliminal
    instruction_subliminal = data.Routine(
        name='instruction_subliminal',
        components=[instruction_subliminal_text, continue_button_2],
    )
    instruction_subliminal.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # Run 'Begin Routine' code from set_trigger_startexp_2
    
    trigNumber = trigger_dict["start/end"]
    
    
    # Run 'Begin Routine' code from set_instruction_subliminal_text
    if language == "english":
        instruction_subliminal_text.text = (
            "You will now see sequences of images\n"
            "in quick succession.\n"
            "Each sequence starts with a fixation cross.\n"
            "Keep your eyes on the centre of the screen and\n"
            "do not move them while the images are shown.\n\n"
            
            "Press any key to continue."
        )
    elif language == "german":
        instruction_subliminal_text.text = (
            "Sie sehen nun Bildsequenzen\n"
            "in schneller Abfolge.\n"
            "Jede Sequenz beginnt mit einem Fixationskreuz.\n"
            "Schauen Sie auf die Bildschirmmitte und bewegen\n"
            "Sie die Augen nicht, während die Bilder zu sehen sind.\n\n"
            
            "Drücken Sie eine beliebige Taste, um fortzufahren."
        )
    elif language == "french":
        instruction_subliminal_text.text = (
            "Vous allez voir des séquences d'images\n"
            "présentées en succession rapide.\n"
            "Chaque séquence commence par une croix de fixation.\n"
            "Gardez les yeux au centre de l'écran et ne les\n"
            "bougez pas pendant que les images s'affichent.\n\n"
            
            "Appuyez sur une touche pour continuer."
        )
    # create starting attributes for continue_button_2
    continue_button_2.keys = []
    continue_button_2.rt = []
    _continue_button_2_allKeys = []
    # allowedKeys looks like a variable, so make sure it exists locally
    if 'allowed_keys' in globals():
        allowed_keys = globals()['allowed_keys']
    # store start times for instruction_subliminal
    instruction_subliminal.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    instruction_subliminal.tStart = globalClock.getTime(format='float')
    instruction_subliminal.status = STARTED
    thisExp.addData('instruction_subliminal.started', instruction_subliminal.tStart)
    instruction_subliminal.maxDuration = None
    # keep track of which components have finished
    instruction_subliminalComponents = instruction_subliminal.components
    for thisComponent in instruction_subliminal.components:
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
    
    # --- Run Routine "instruction_subliminal" ---
    thisExp.currentRoutine = instruction_subliminal
    instruction_subliminal.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        # Run 'Each Frame' code from set_trigger_startexp_2
        if frameN == 0:
            bids.trigger(trigNumber, stim=instruction_subliminal_text, label="start_fast_seq")
        
        
        # *instruction_subliminal_text* updates
        
        # if instruction_subliminal_text is starting this frame...
        if instruction_subliminal_text.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            instruction_subliminal_text.frameNStart = frameN  # exact frame index
            instruction_subliminal_text.tStart = t  # local t and not account for scr refresh
            instruction_subliminal_text.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(instruction_subliminal_text, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'instruction_subliminal_text.started')
            # update status
            instruction_subliminal_text.status = STARTED
            instruction_subliminal_text.setAutoDraw(True)
        
        # if instruction_subliminal_text is active this frame...
        if instruction_subliminal_text.status == STARTED:
            # update params
            pass
        # Run 'Each Frame' code from bids_instruc
        ## schedule bids trigger setting
        
        bids.schedule_onset(instruction_subliminal_text,
                                type_of_stimulus="instructions",
                                component_label="instruction_subliminal")
        
        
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
                currentRoutine=instruction_subliminal,
            )
            # skip the frame we paused on
            continue
        
        # has a Component requested the Routine to end?
        if not continueRoutine:
            instruction_subliminal.forceEnded = routineForceEnded = True
        # has the Routine been forcibly ended?
        if instruction_subliminal.forceEnded or routineForceEnded:
            break
        # has every Component finished?
        continueRoutine = False
        for thisComponent in instruction_subliminal.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "instruction_subliminal" ---
    for thisComponent in instruction_subliminal.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for instruction_subliminal
    instruction_subliminal.tStop = globalClock.getTime(format='float')
    instruction_subliminal.tStopRefresh = tThisFlipGlobal
    thisExp.addData('instruction_subliminal.stopped', instruction_subliminal.tStop)
    # Run 'End Routine' code from bids_instruc
    # log offset at last frame of routine
    
    bids.mark_offset(instruction_subliminal_text)
    
    # check responses
    if continue_button_2.keys in ['', [], None]:  # No response was made
        continue_button_2.keys = None
    thisExp.addData('continue_button_2.keys',continue_button_2.keys)
    if continue_button_2.keys != None:  # we had a response
        thisExp.addData('continue_button_2.rt', continue_button_2.rt)
        thisExp.addData('continue_button_2.duration', continue_button_2.duration)
    thisExp.nextEntry()
    # the Routine "instruction_subliminal" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    
    # --- Prepare to start Routine "instruction_subliminal_02" ---
    # create an object to store info about Routine instruction_subliminal_02
    instruction_subliminal_02 = data.Routine(
        name='instruction_subliminal_02',
        components=[instruction_subliminal_text_2, continue_button_3],
    )
    instruction_subliminal_02.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # Run 'Begin Routine' code from set_instruction_subliminal_test_2
    if language == "english":
        instruction_subliminal_text_2.text = (
            "After each sequence, you will answer a question\n"
            "about it. The question tells you which keys to use.\n\n"
            "In some sequences you might not be able to\n"
            "recognise all the objects shown.\n"
            "Please still respond to the questions -\n"
            "use your intuition.\n\n"
            "This will take a few minutes.\n"
            "Press any key to start."
        )
    elif language == "german":
        instruction_subliminal_text_2.text = (
            "Nach jeder Sequenz beantworten Sie eine Frage dazu.\n"
            "Die Frage zeigt Ihnen, welche Tasten Sie nutzen.\n\n"
            "Bei manchen Sequenzen können Sie möglicherweise\n"
            "nicht alle gezeigten Objekte erkennen.\n"
            "Bitte beantworten Sie die Fragen trotzdem -\n"
            "verlassen Sie sich auf Ihre Intuition.\n\n"
            "Dies dauert einige Minuten.\n"
            "Drücken Sie eine beliebige Taste, um zu beginnen."
        )
    elif language == "french":
        instruction_subliminal_text_2.text = (
            "Après chaque séquence, vous répondrez à une question.\n"
            "La question indique les touches à utiliser.\n\n"
            "Pour certaines séquences, vous ne pourrez peut-être\n"
            "pas reconnaître tous les objets présentés.\n"
            "Répondez quand même aux questions -\n"
            "fiez-vous à votre intuition.\n\n"
            "Cela prendra quelques minutes.\n"
            "Appuyez sur une touche pour commencer."
        )
    # create starting attributes for continue_button_3
    continue_button_3.keys = []
    continue_button_3.rt = []
    _continue_button_3_allKeys = []
    # allowedKeys looks like a variable, so make sure it exists locally
    if 'allowed_keys' in globals():
        allowed_keys = globals()['allowed_keys']
    # store start times for instruction_subliminal_02
    instruction_subliminal_02.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    instruction_subliminal_02.tStart = globalClock.getTime(format='float')
    instruction_subliminal_02.status = STARTED
    thisExp.addData('instruction_subliminal_02.started', instruction_subliminal_02.tStart)
    instruction_subliminal_02.maxDuration = None
    # keep track of which components have finished
    instruction_subliminal_02Components = instruction_subliminal_02.components
    for thisComponent in instruction_subliminal_02.components:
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
    
    # --- Run Routine "instruction_subliminal_02" ---
    thisExp.currentRoutine = instruction_subliminal_02
    instruction_subliminal_02.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *instruction_subliminal_text_2* updates
        
        # if instruction_subliminal_text_2 is starting this frame...
        if instruction_subliminal_text_2.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            instruction_subliminal_text_2.frameNStart = frameN  # exact frame index
            instruction_subliminal_text_2.tStart = t  # local t and not account for scr refresh
            instruction_subliminal_text_2.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(instruction_subliminal_text_2, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'instruction_subliminal_text_2.started')
            # update status
            instruction_subliminal_text_2.status = STARTED
            instruction_subliminal_text_2.setAutoDraw(True)
        
        # if instruction_subliminal_text_2 is active this frame...
        if instruction_subliminal_text_2.status == STARTED:
            # update params
            pass
        # Run 'Each Frame' code from bids_instruc_2
        ## schedule bids trigger setting
        
        bids.schedule_onset(instruction_subliminal_text_2,
                                type_of_stimulus="instructions",
                                component_label="instruction_subliminal_02")
        
        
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
                currentRoutine=instruction_subliminal_02,
            )
            # skip the frame we paused on
            continue
        
        # has a Component requested the Routine to end?
        if not continueRoutine:
            instruction_subliminal_02.forceEnded = routineForceEnded = True
        # has the Routine been forcibly ended?
        if instruction_subliminal_02.forceEnded or routineForceEnded:
            break
        # has every Component finished?
        continueRoutine = False
        for thisComponent in instruction_subliminal_02.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "instruction_subliminal_02" ---
    for thisComponent in instruction_subliminal_02.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for instruction_subliminal_02
    instruction_subliminal_02.tStop = globalClock.getTime(format='float')
    instruction_subliminal_02.tStopRefresh = tThisFlipGlobal
    thisExp.addData('instruction_subliminal_02.stopped', instruction_subliminal_02.tStop)
    # Run 'End Routine' code from bids_instruc_2
    # log offset at last frame of routine
    
    bids.mark_offset(instruction_subliminal_text_2)
    
    # check responses
    if continue_button_3.keys in ['', [], None]:  # No response was made
        continue_button_3.keys = None
    thisExp.addData('continue_button_3.keys',continue_button_3.keys)
    if continue_button_3.keys != None:  # we had a response
        thisExp.addData('continue_button_3.rt', continue_button_3.rt)
        thisExp.addData('continue_button_3.duration', continue_button_3.duration)
    thisExp.nextEntry()
    # the Routine "instruction_subliminal_02" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    
    # set up handler to look after randomisation of conditions etc
    fast_sequences_pair_loop = data.TrialHandler2(
        name='fast_sequences_pair_loop',
        nReps=fs_n_pairs, 
        method='sequential', 
        extraInfo=expInfo, 
        originPath=-1, 
        trialList=[None], 
        seed=None, 
        isTrials=False, 
    )
    thisExp.addLoop(fast_sequences_pair_loop)  # add the loop to the experiment
    thisFast_sequences_pair_loop = fast_sequences_pair_loop.trialList[0]  # so we can initialise stimuli with some values
    # abbreviate parameter names if possible (e.g. rgb = thisFast_sequences_pair_loop.rgb)
    if thisFast_sequences_pair_loop != None:
        for paramName in thisFast_sequences_pair_loop:
            globals()[paramName] = thisFast_sequences_pair_loop[paramName]
    
    for thisFast_sequences_pair_loop in fast_sequences_pair_loop:
        fast_sequences_pair_loop.status = STARTED
        if hasattr(thisFast_sequences_pair_loop, 'status'):
            thisFast_sequences_pair_loop.status = STARTED
        currentLoop = fast_sequences_pair_loop
        thisExp.timestampOnFlip(win, 'thisRow.t', format=globalClock.format)
        # abbreviate parameter names if possible (e.g. rgb = thisFast_sequences_pair_loop.rgb)
        if thisFast_sequences_pair_loop != None:
            for paramName in thisFast_sequences_pair_loop:
                globals()[paramName] = thisFast_sequences_pair_loop[paramName]
        
        # set up handler to look after randomisation of conditions etc
        fast_sequences_subliminal_outer_loop = data.TrialHandler2(
            name='fast_sequences_subliminal_outer_loop',
            nReps=1.0, 
            method='sequential', 
            extraInfo=expInfo, 
            originPath=-1, 
            trialList=data.importConditions(
            f"sequences/fastseq_subliminal_{ppt_id}.xlsx", 
            selection=[fast_sequences_pair_loop.thisN]
        )
        , 
            seed=None, 
            isTrials=True, 
        )
        thisExp.addLoop(fast_sequences_subliminal_outer_loop)  # add the loop to the experiment
        thisFast_sequences_subliminal_outer_loop = fast_sequences_subliminal_outer_loop.trialList[0]  # so we can initialise stimuli with some values
        # abbreviate parameter names if possible (e.g. rgb = thisFast_sequences_subliminal_outer_loop.rgb)
        if thisFast_sequences_subliminal_outer_loop != None:
            for paramName in thisFast_sequences_subliminal_outer_loop:
                globals()[paramName] = thisFast_sequences_subliminal_outer_loop[paramName]
        if thisSession is not None:
            # if running in a Session with a Liaison client, send data up to now
            thisSession.sendExperimentData()
        
        for thisFast_sequences_subliminal_outer_loop in fast_sequences_subliminal_outer_loop:
            fast_sequences_subliminal_outer_loop.status = STARTED
            if hasattr(thisFast_sequences_subliminal_outer_loop, 'status'):
                thisFast_sequences_subliminal_outer_loop.status = STARTED
            currentLoop = fast_sequences_subliminal_outer_loop
            thisExp.timestampOnFlip(win, 'thisRow.t', format=globalClock.format)
            if thisSession is not None:
                # if running in a Session with a Liaison client, send data up to now
                thisSession.sendExperimentData()
            # abbreviate parameter names if possible (e.g. rgb = thisFast_sequences_subliminal_outer_loop.rgb)
            if thisFast_sequences_subliminal_outer_loop != None:
                for paramName in thisFast_sequences_subliminal_outer_loop:
                    globals()[paramName] = thisFast_sequences_subliminal_outer_loop[paramName]
            
            # --- Prepare to start Routine "fixation_subliminal" ---
            # create an object to store info about Routine fixation_subliminal
            fixation_subliminal = data.Routine(
                name='fixation_subliminal',
                components=[fix_cross_2],
            )
            fixation_subliminal.status = NOT_STARTED
            continueRoutine = True
            # update component parameters for each repeat
            # store start times for fixation_subliminal
            fixation_subliminal.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
            fixation_subliminal.tStart = globalClock.getTime(format='float')
            fixation_subliminal.status = STARTED
            thisExp.addData('fixation_subliminal.started', fixation_subliminal.tStart)
            fixation_subliminal.maxDuration = None
            # keep track of which components have finished
            fixation_subliminalComponents = fixation_subliminal.components
            for thisComponent in fixation_subliminal.components:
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
            
            # --- Run Routine "fixation_subliminal" ---
            thisExp.currentRoutine = fixation_subliminal
            fixation_subliminal.forceEnded = routineForceEnded = not continueRoutine
            while continueRoutine:
                # if trial has changed, end Routine now
                if hasattr(thisFast_sequences_subliminal_outer_loop, 'status') and thisFast_sequences_subliminal_outer_loop.status == STOPPING:
                    continueRoutine = False
                # get current time
                t = routineTimer.getTime()
                tThisFlip = win.getFutureFlipTime(clock=routineTimer)
                tThisFlipGlobal = win.getFutureFlipTime(clock=None)
                frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
                # update/draw components on each frame
                # Run 'Each Frame' code from set_trigger_fix_cross_2
                if frameN == 0:
                    bids.trigger(trigger_dict["fixation cross ITI"], stim=fix_cross_2, label="fixcross_fast_seq_subliminal")
                
                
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
                    if tThisFlipGlobal > fix_cross_2.tStartRefresh + fix_cross_dur_jit-frameTolerance:
                        # keep track of stop time/frame for later
                        fix_cross_2.tStop = t  # not accounting for scr refresh
                        fix_cross_2.tStopRefresh = tThisFlipGlobal  # on global time
                        fix_cross_2.frameNStop = frameN  # exact frame index
                        # add timestamp to datafile
                        thisExp.timestampOnFlip(win, 'fix_cross_2.stopped')
                        # update status
                        fix_cross_2.status = FINISHED
                        fix_cross_2.setAutoDraw(False)
                # Run 'Each Frame' code from bids_fix_cross_2
                
                
                bids.schedule_onset(fix_cross_2,
                                        type_of_stimulus="fix_cross",
                                        component_label="fix_cross_seq_begin_subliminal",
                trial_num = int(fs_trial) - 1)
                
                # Run 'Each Frame' code from preload_subliminal
                # frameN == 1: the cross is already on screen, so the slow disk/GPU loading only
                # delays the next flip of the (unchanged) cross instead of prolonging a stimulus.
                if frameN == 1:
                    sub_files = [mask_img_1, fast_img_1, mask_img_2, fast_img_2,
                                 mask_img_3, fast_img_3, mask_img_4, fast_img_4,
                                 mask_img_5, fast_img_5,
                                 mask_post]
                    for _i, _stim in enumerate(sub_pool):
                        _stim.image = sub_files[_i]
                        # images get target_contrast; masks keep full contrast
                        _stim.contrast = target_contrast if _i in sub_img_idx else 1.0
                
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
                        currentRoutine=fixation_subliminal,
                    )
                    # skip the frame we paused on
                    continue
                
                # has a Component requested the Routine to end?
                if not continueRoutine:
                    fixation_subliminal.forceEnded = routineForceEnded = True
                # has the Routine been forcibly ended?
                if fixation_subliminal.forceEnded or routineForceEnded:
                    break
                # has every Component finished?
                continueRoutine = False
                for thisComponent in fixation_subliminal.components:
                    if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                        continueRoutine = True
                        break  # at least one component has not yet finished
                
                # refresh the screen
                if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                    win.flip()
            
            # --- Ending Routine "fixation_subliminal" ---
            for thisComponent in fixation_subliminal.components:
                if hasattr(thisComponent, "setAutoDraw"):
                    thisComponent.setAutoDraw(False)
            # store stop times for fixation_subliminal
            fixation_subliminal.tStop = globalClock.getTime(format='float')
            fixation_subliminal.tStopRefresh = tThisFlipGlobal
            thisExp.addData('fixation_subliminal.stopped', fixation_subliminal.tStop)
            # Run 'End Routine' code from bids_fix_cross_2
            
            bids.mark_offset(fix_cross_2)
            # the Routine "fixation_subliminal" was not non-slip safe, so reset the non-slip timer
            routineTimer.reset()
            
            # --- Prepare to start Routine "fast_seq_subliminal" ---
            # create an object to store info about Routine fast_seq_subliminal
            fast_seq_subliminal = data.Routine(
                name='fast_seq_subliminal',
                components=[seq_keepalive],
            )
            fast_seq_subliminal.status = NOT_STARTED
            continueRoutine = True
            # update component parameters for each repeat
            # Run 'Begin Routine' code from run_subliminal_seq
            n_short = n_frames(mask_dur_short_sub)
            n_img = n_frames(fast_img_dur_sub)
            trig_mask = trigger_dict["mask presentation"]
            trig_imgs = [image_num_trg_1, image_num_trg_2, image_num_trg_3,
                         image_num_trg_4, image_num_trg_5]
            
            seq_events = []
            for _k in range(5):
                seq_events.append(dict(stim=sub_pool[2 * _k], n=n_short, trig=trig_mask,
                                       file=sub_files[2 * _k], kind="mask_short",
                                       label="fast_mask_pres_subliminal", pos=_k + 1))
                seq_events.append(dict(stim=sub_pool[2 * _k + 1], n=n_img, trig=trig_imgs[_k],
                                       file=sub_files[2 * _k + 1], kind="image_fast_subliminal",
                                       label="fast_img_pres_subliminal", pos=_k + 1))
            if mask_dur_end_sub > 0:
                seq_events.append(dict(stim=sub_pool[10], n=n_frames(mask_dur_end_sub), trig=trig_mask,
                                       file=sub_files[10], kind="mask_end",
                                       label="end_mask_pres_subliminal", pos=None))
            # one blank frame: its flip time is the offset of the last stimulus
            seq_events.append(dict(stim=None, n=1, trig=None, file=None,
                                   kind="blank", label="blank_after_seq", pos=None))
            
            seq_i = 0       # index of the event currently on screen
            seq_frame = 0   # frames already drawn for that event
            seq_trial = int(fs_trial) - 1
            
            def _seq_fire(ev):
                """Runs right after the flip that shows `ev`: timestamp + trigger."""
                ev['trig_abs'] = bids.now()
                if ev['trig'] is not None:
                    try:
                        send_trigger(int(ev['trig']))
                    except Exception as e:
                        print(f"[trigger] send failed for {ev['trig']}: {e}")
                    bids._record_trigger(int(ev['trig']), ev['trig_abs'],
                                         label=ev['label'], trial_num=seq_trial)
            
            # store start times for fast_seq_subliminal
            fast_seq_subliminal.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
            fast_seq_subliminal.tStart = globalClock.getTime(format='float')
            fast_seq_subliminal.status = STARTED
            thisExp.addData('fast_seq_subliminal.started', fast_seq_subliminal.tStart)
            fast_seq_subliminal.maxDuration = None
            # keep track of which components have finished
            fast_seq_subliminalComponents = fast_seq_subliminal.components
            for thisComponent in fast_seq_subliminal.components:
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
            
            # --- Run Routine "fast_seq_subliminal" ---
            thisExp.currentRoutine = fast_seq_subliminal
            fast_seq_subliminal.forceEnded = routineForceEnded = not continueRoutine
            while continueRoutine:
                # if trial has changed, end Routine now
                if hasattr(thisFast_sequences_subliminal_outer_loop, 'status') and thisFast_sequences_subliminal_outer_loop.status == STOPPING:
                    continueRoutine = False
                # get current time
                t = routineTimer.getTime()
                tThisFlip = win.getFutureFlipTime(clock=routineTimer)
                tThisFlipGlobal = win.getFutureFlipTime(clock=None)
                frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
                # update/draw components on each frame
                # Run 'Each Frame' code from run_subliminal_seq
                if seq_i < len(seq_events):
                    _ev = seq_events[seq_i]
                    if seq_frame == 0:
                        win.timeOnFlip(_ev, 'onset_abs')   # globalClock time of the flip
                        win.callOnFlip(_seq_fire, _ev)
                    if _ev['stim'] is not None:
                        _ev['stim'].draw()
                    seq_frame += 1
                    if seq_frame >= _ev['n']:
                        seq_i += 1
                        seq_frame = 0
                else:
                    continueRoutine = False   # blank frame already flipped; end without another flip
                
                # *seq_keepalive* updates
                
                # if seq_keepalive is starting this frame...
                if seq_keepalive.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    seq_keepalive.frameNStart = frameN  # exact frame index
                    seq_keepalive.tStart = t  # local t and not account for scr refresh
                    seq_keepalive.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(seq_keepalive, 'tStartRefresh')  # time at next scr refresh
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'seq_keepalive.started')
                    # update status
                    seq_keepalive.status = STARTED
                    seq_keepalive.setAutoDraw(True)
                
                # if seq_keepalive is active this frame...
                if seq_keepalive.status == STARTED:
                    # update params
                    pass
                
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
                        currentRoutine=fast_seq_subliminal,
                    )
                    # skip the frame we paused on
                    continue
                
                # has a Component requested the Routine to end?
                if not continueRoutine:
                    fast_seq_subliminal.forceEnded = routineForceEnded = True
                # has the Routine been forcibly ended?
                if fast_seq_subliminal.forceEnded or routineForceEnded:
                    break
                # has every Component finished?
                continueRoutine = False
                for thisComponent in fast_seq_subliminal.components:
                    if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                        continueRoutine = True
                        break  # at least one component has not yet finished
                
                # refresh the screen
                if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                    win.flip()
            
            # --- Ending Routine "fast_seq_subliminal" ---
            for thisComponent in fast_seq_subliminal.components:
                if hasattr(thisComponent, "setAutoDraw"):
                    thisComponent.setAutoDraw(False)
            # store stop times for fast_seq_subliminal
            fast_seq_subliminal.tStop = globalClock.getTime(format='float')
            fast_seq_subliminal.tStopRefresh = tThisFlipGlobal
            thisExp.addData('fast_seq_subliminal.stopped', fast_seq_subliminal.tStop)
            # Run 'End Routine' code from run_subliminal_seq
            # Real on-screen duration = flip time of the next event - own flip time.
            for _i, _ev in enumerate(seq_events[:-1]):
                _t_on = _ev.get('onset_abs')
                _t_off = seq_events[_i + 1].get('onset_abs')
                if _t_on is None or _t_off is None:
                    continue   # routine aborted (escape)
                _n_shown = int(round((_t_off - _t_on) / frameDur))
                _row = {"onset": bids._rel(_t_on), "duration": _t_off - _t_on,
                        "type_of_stimulus": _ev['kind'], "component_label": _ev['label'],
                        "trial_num": seq_trial, "seq_position": _ev['pos'],
                        "stim_file": _ev['file'],
                        "n_frames_requested": _ev['n'], "n_frames_shown": _n_shown,
                        "contrast": _ev['stim'].contrast}
                _row.update(bids.defaults)
                if _ev['trig'] is not None and _ev.get('trig_abs') is not None:
                    bids._attach_trigger(_row, int(_ev['trig']), _ev['trig_abs'])
                bids.rows.append(_row)
                if _n_shown != _ev['n']:
                    log(f"[timing] seq {seq_trial} {_ev['label']} pos={_ev['pos']}: "
                        f"{_n_shown} frames shown, {_ev['n']} requested")
            # the Routine "fast_seq_subliminal" was not non-slip safe, so reset the non-slip timer
            routineTimer.reset()
            
            # --- Prepare to start Routine "question_subliminal_seq" ---
            # create an object to store info about Routine question_subliminal_seq
            question_subliminal_seq = data.Routine(
                name='question_subliminal_seq',
                components=[question_subliminal_text, key_resp, image_quest_fastseq_2, sub_label_yes, sub_label_no],
            )
            question_subliminal_seq.status = NOT_STARTED
            continueRoutine = True
            # update component parameters for each repeat
            # Run 'Begin Routine' code from set_question_fastseq_text_2
            if language == "english":
                question_subliminal_text.text = ("Was this image in the sequence? "
                                                 "Press the left key for yes or the right key for no.")
                label_yes, label_no = "yes", "no"
            elif language == "german":
                question_subliminal_text.text = ("War dieses Bild in der Sequenz? "
                                                 "Drücken Sie die linke Taste für ja oder die rechte Taste für nein.")
                label_yes, label_no = "ja", "nein"
            elif language == "french":
                question_subliminal_text.text = ("Cette image faisait-elle partie de la séquence ? "
                                                 "Appuyez sur la touche gauche pour oui ou sur la touche droite pour non.")
                label_yes, label_no = "oui", "non"
            # create starting attributes for key_resp
            key_resp.keys = []
            key_resp.rt = []
            _key_resp_allKeys = []
            image_quest_fastseq_2.setImage(prompt_image)
            sub_label_yes.setText(label_yes)
            sub_label_no.setText(label_no)
            # Run 'Begin Routine' code from slider_keys_2
            confirm_t = None                 # routine time when the response was given
            confirm_dur = 0.2                # feedback duration in s
            label_default_color = 'white'    # current colour of sub_label_yes / sub_label_no
            label_confirm_color = 'blue'
            sub_label_yes.color = label_default_color
            sub_label_no.color = label_default_color
            # Run 'Begin Routine' code from set_trigger_prompt_response_2
            response_trigger_sent = False
            key_resp.keys = None
            
            
            # store start times for question_subliminal_seq
            question_subliminal_seq.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
            question_subliminal_seq.tStart = globalClock.getTime(format='float')
            question_subliminal_seq.status = STARTED
            thisExp.addData('question_subliminal_seq.started', question_subliminal_seq.tStart)
            question_subliminal_seq.maxDuration = None
            # keep track of which components have finished
            question_subliminal_seqComponents = question_subliminal_seq.components
            for thisComponent in question_subliminal_seq.components:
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
            
            # --- Run Routine "question_subliminal_seq" ---
            thisExp.currentRoutine = question_subliminal_seq
            question_subliminal_seq.forceEnded = routineForceEnded = not continueRoutine
            while continueRoutine:
                # if trial has changed, end Routine now
                if hasattr(thisFast_sequences_subliminal_outer_loop, 'status') and thisFast_sequences_subliminal_outer_loop.status == STOPPING:
                    continueRoutine = False
                # get current time
                t = routineTimer.getTime()
                tThisFlip = win.getFutureFlipTime(clock=routineTimer)
                tThisFlipGlobal = win.getFutureFlipTime(clock=None)
                frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
                # update/draw components on each frame
                # Run 'Each Frame' code from set_trigger_prompt_question_2
                if frameN == 0:
                    bids.trigger(trigger_dict["prompt_question_sub"], stim=question_subliminal_text, label="prompt_subliminal_seq")
                
                
                # *question_subliminal_text* updates
                
                # if question_subliminal_text is starting this frame...
                if question_subliminal_text.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    question_subliminal_text.frameNStart = frameN  # exact frame index
                    question_subliminal_text.tStart = t  # local t and not account for scr refresh
                    question_subliminal_text.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(question_subliminal_text, 'tStartRefresh')  # time at next scr refresh
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'question_subliminal_text.started')
                    # update status
                    question_subliminal_text.status = STARTED
                    question_subliminal_text.setAutoDraw(True)
                
                # if question_subliminal_text is active this frame...
                if question_subliminal_text.status == STARTED:
                    # update params
                    pass
                
                # *key_resp* updates
                waitOnFlip = False
                
                # if key_resp is starting this frame...
                if key_resp.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    key_resp.frameNStart = frameN  # exact frame index
                    key_resp.tStart = t  # local t and not account for scr refresh
                    key_resp.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(key_resp, 'tStartRefresh')  # time at next scr refresh
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'key_resp.started')
                    # update status
                    key_resp.status = STARTED
                    # keyboard checking is just starting
                    waitOnFlip = True
                    win.callOnFlip(key_resp.clock.reset)  # t=0 on next screen flip
                    win.callOnFlip(key_resp.clearEvents, eventType='keyboard')  # clear events on next screen flip
                if key_resp.status == STARTED and not waitOnFlip:
                    theseKeys = key_resp.getKeys(keyList=[sub_yes_key, sub_no_key], ignoreKeys=["escape"], waitRelease=True)
                    _key_resp_allKeys.extend(theseKeys)
                    if len(_key_resp_allKeys):
                        key_resp.keys = _key_resp_allKeys[0].name  # just the first key pressed
                        key_resp.rt = _key_resp_allKeys[0].rt
                        key_resp.duration = _key_resp_allKeys[0].duration
                        # a response ends the routine
                        continueRoutine = False
                
                # *image_quest_fastseq_2* updates
                
                # if image_quest_fastseq_2 is starting this frame...
                if image_quest_fastseq_2.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    image_quest_fastseq_2.frameNStart = frameN  # exact frame index
                    image_quest_fastseq_2.tStart = t  # local t and not account for scr refresh
                    image_quest_fastseq_2.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(image_quest_fastseq_2, 'tStartRefresh')  # time at next scr refresh
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'image_quest_fastseq_2.started')
                    # update status
                    image_quest_fastseq_2.status = STARTED
                    image_quest_fastseq_2.setAutoDraw(True)
                
                # if image_quest_fastseq_2 is active this frame...
                if image_quest_fastseq_2.status == STARTED:
                    # update params
                    pass
                # Run 'Each Frame' code from bids_question_presentation_2
                
                
                bids.schedule_onset(question_subliminal_text,
                                        type_of_stimulus="probe_question_subliminal",
                                        component_label="subliminal_question_pres",
                trial_num = int(fs_trial) - 1)
                
                
                # *sub_label_yes* updates
                
                # if sub_label_yes is starting this frame...
                if sub_label_yes.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    sub_label_yes.frameNStart = frameN  # exact frame index
                    sub_label_yes.tStart = t  # local t and not account for scr refresh
                    sub_label_yes.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(sub_label_yes, 'tStartRefresh')  # time at next scr refresh
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'sub_label_yes.started')
                    # update status
                    sub_label_yes.status = STARTED
                    sub_label_yes.setAutoDraw(True)
                
                # if sub_label_yes is active this frame...
                if sub_label_yes.status == STARTED:
                    # update params
                    pass
                
                # *sub_label_no* updates
                
                # if sub_label_no is starting this frame...
                if sub_label_no.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    sub_label_no.frameNStart = frameN  # exact frame index
                    sub_label_no.tStart = t  # local t and not account for scr refresh
                    sub_label_no.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(sub_label_no, 'tStartRefresh')  # time at next scr refresh
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'sub_label_no.started')
                    # update status
                    sub_label_no.status = STARTED
                    sub_label_no.setAutoDraw(True)
                
                # if sub_label_no is active this frame...
                if sub_label_no.status == STARTED:
                    # update params
                    pass
                # Run 'Each Frame' code from slider_keys_2
                if confirm_t is None:
                    if key_resp.keys:
                        if key_resp.keys == sub_yes_key:
                            sub_label_yes.color = label_confirm_color
                        elif key_resp.keys == sub_no_key:
                            sub_label_no.color = label_confirm_color
                        confirm_t = t
                elif t - confirm_t >= confirm_dur:
                    continueRoutine = False
                # Run 'Each Frame' code from set_trigger_prompt_response_2
                if key_resp.keys is not None and not response_trigger_sent:
                    bids.trigger(trigger_dict["prompt_response"], on_flip=False)
                    response_trigger_sent = True
                    core.wait(0.005)
                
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
                        currentRoutine=question_subliminal_seq,
                    )
                    # skip the frame we paused on
                    continue
                
                # has a Component requested the Routine to end?
                if not continueRoutine:
                    question_subliminal_seq.forceEnded = routineForceEnded = True
                # has the Routine been forcibly ended?
                if question_subliminal_seq.forceEnded or routineForceEnded:
                    break
                # has every Component finished?
                continueRoutine = False
                for thisComponent in question_subliminal_seq.components:
                    if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                        continueRoutine = True
                        break  # at least one component has not yet finished
                
                # refresh the screen
                if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                    win.flip()
            
            # --- Ending Routine "question_subliminal_seq" ---
            for thisComponent in question_subliminal_seq.components:
                if hasattr(thisComponent, "setAutoDraw"):
                    thisComponent.setAutoDraw(False)
            # store stop times for question_subliminal_seq
            question_subliminal_seq.tStop = globalClock.getTime(format='float')
            question_subliminal_seq.tStopRefresh = tThisFlipGlobal
            thisExp.addData('question_subliminal_seq.stopped', question_subliminal_seq.tStop)
            # check responses
            if key_resp.keys in ['', [], None]:  # No response was made
                key_resp.keys = None
            fast_sequences_subliminal_outer_loop.addData('key_resp.keys',key_resp.keys)
            if key_resp.keys != None:  # we had a response
                fast_sequences_subliminal_outer_loop.addData('key_resp.rt', key_resp.rt)
                fast_sequences_subliminal_outer_loop.addData('key_resp.duration', key_resp.duration)
            # Run 'End Routine' code from bids_question_presentation_2
            
            bids.mark_offset(question_subliminal_text)
            # Run 'End Routine' code from slider_keys_2
            sub_response = int(key_resp.keys == sub_yes_key) if key_resp.keys else None   # 1 = yes, 0 = no
            fastseq_rt = key_resp.rt if key_resp.keys else None
            fastseq_correct = int(sub_response == int(prompt_in_seq))
            thisExp.addData('fastseq_response_subliminal', sub_response)
            thisExp.addData('fastseq_rt_subliminal', fastseq_rt)
            thisExp.addData('fastseq_correct_subliminal', fastseq_correct)
            print("\ncorrect? subliminal: ", bool(fastseq_correct), "\n")
            fastseq_n_correct += fastseq_correct
            fastseq_n_trials += 1
            # Run 'End Routine' code from bids_fastseq_response_2
            if sub_response is not None:
                bids.add_instant("fastseq_subliminal_resp",
                                 trial_num=int(fs_trial) - 1,
                                 response=sub_response,
                                 response_meaning="in_sequence" if sub_response else "not_in_sequence",
                                 response_time=fastseq_rt,
                                 correct=fastseq_correct,
                                 expected_response=int(prompt_in_seq),
                                 component_label="oldnew_subliminal_login")
            # the Routine "question_subliminal_seq" was not non-slip safe, so reset the non-slip timer
            routineTimer.reset()
            # mark thisFast_sequences_subliminal_outer_loop as finished
            if hasattr(thisFast_sequences_subliminal_outer_loop, 'status'):
                thisFast_sequences_subliminal_outer_loop.status = FINISHED
            # if awaiting a pause, pause now
            if fast_sequences_subliminal_outer_loop.status == PAUSED:
                thisExp.status = PAUSED
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[globalClock], 
                )
                # once done pausing, restore running status
                fast_sequences_subliminal_outer_loop.status = STARTED
            thisExp.nextEntry()
            
        # completed 1.0 repeats of 'fast_sequences_subliminal_outer_loop'
        fast_sequences_subliminal_outer_loop.status = FINISHED
        
        if thisSession is not None:
            # if running in a Session with a Liaison client, send data up to now
            thisSession.sendExperimentData()
        
        # set up handler to look after randomisation of conditions etc
        fast_sequences_outer_loop = data.TrialHandler2(
            name='fast_sequences_outer_loop',
            nReps=1.0, 
            method='sequential', 
            extraInfo=expInfo, 
            originPath=-1, 
            trialList=data.importConditions(
            f"sequences/fastseq_visible_{ppt_id}.xlsx", 
            selection=[fast_sequences_pair_loop.thisN]
        )
        , 
            seed=None, 
            isTrials=True, 
        )
        thisExp.addLoop(fast_sequences_outer_loop)  # add the loop to the experiment
        thisFast_sequences_outer_loop = fast_sequences_outer_loop.trialList[0]  # so we can initialise stimuli with some values
        # abbreviate parameter names if possible (e.g. rgb = thisFast_sequences_outer_loop.rgb)
        if thisFast_sequences_outer_loop != None:
            for paramName in thisFast_sequences_outer_loop:
                globals()[paramName] = thisFast_sequences_outer_loop[paramName]
        if thisSession is not None:
            # if running in a Session with a Liaison client, send data up to now
            thisSession.sendExperimentData()
        
        for thisFast_sequences_outer_loop in fast_sequences_outer_loop:
            fast_sequences_outer_loop.status = STARTED
            if hasattr(thisFast_sequences_outer_loop, 'status'):
                thisFast_sequences_outer_loop.status = STARTED
            currentLoop = fast_sequences_outer_loop
            thisExp.timestampOnFlip(win, 'thisRow.t', format=globalClock.format)
            if thisSession is not None:
                # if running in a Session with a Liaison client, send data up to now
                thisSession.sendExperimentData()
            # abbreviate parameter names if possible (e.g. rgb = thisFast_sequences_outer_loop.rgb)
            if thisFast_sequences_outer_loop != None:
                for paramName in thisFast_sequences_outer_loop:
                    globals()[paramName] = thisFast_sequences_outer_loop[paramName]
            
            # --- Prepare to start Routine "fixation" ---
            # create an object to store info about Routine fixation
            fixation = data.Routine(
                name='fixation',
                components=[fix_cross],
            )
            fixation.status = NOT_STARTED
            continueRoutine = True
            # update component parameters for each repeat
            # Run 'Begin Routine' code from set_trigger_fix_cross
            
            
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
            thisExp.currentRoutine = fixation
            fixation.forceEnded = routineForceEnded = not continueRoutine
            while continueRoutine:
                # if trial has changed, end Routine now
                if hasattr(thisFast_sequences_outer_loop, 'status') and thisFast_sequences_outer_loop.status == STOPPING:
                    continueRoutine = False
                # get current time
                t = routineTimer.getTime()
                tThisFlip = win.getFutureFlipTime(clock=routineTimer)
                tThisFlipGlobal = win.getFutureFlipTime(clock=None)
                frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
                # update/draw components on each frame
                # Run 'Each Frame' code from set_trigger_fix_cross
                if frameN == 0:
                    bids.trigger(trigger_dict["fixation cross ITI"], stim=fix_cross, label="fixcross_fast_seq")
                
                
                # *fix_cross* updates
                
                # if fix_cross is starting this frame...
                if fix_cross.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    fix_cross.frameNStart = frameN  # exact frame index
                    fix_cross.tStart = t  # local t and not account for scr refresh
                    fix_cross.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(fix_cross, 'tStartRefresh')  # time at next scr refresh
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'fix_cross.started')
                    # update status
                    fix_cross.status = STARTED
                    fix_cross.setAutoDraw(True)
                
                # if fix_cross is active this frame...
                if fix_cross.status == STARTED:
                    # update params
                    pass
                
                # if fix_cross is stopping this frame...
                if fix_cross.status == STARTED:
                    # is it time to stop? (based on global clock, using actual start)
                    if tThisFlipGlobal > fix_cross.tStartRefresh + fix_cross_dur_jit-frameTolerance:
                        # keep track of stop time/frame for later
                        fix_cross.tStop = t  # not accounting for scr refresh
                        fix_cross.tStopRefresh = tThisFlipGlobal  # on global time
                        fix_cross.frameNStop = frameN  # exact frame index
                        # add timestamp to datafile
                        thisExp.timestampOnFlip(win, 'fix_cross.stopped')
                        # update status
                        fix_cross.status = FINISHED
                        fix_cross.setAutoDraw(False)
                # Run 'Each Frame' code from bids_fix_cross
                
                
                bids.schedule_onset(fix_cross,
                                        type_of_stimulus="fix_cross",
                                        component_label="fix_cross_seq_begin",
                trial_num = int(fs_trial) - 1)
                
                # Run 'Each Frame' code from preload_visible
                if frameN == 1:
                    vis_files = [mask_img_1, fast_img_1, mask_img_2, fast_img_2,
                                 mask_img_3, fast_img_3, mask_img_4, fast_img_4,
                                 mask_img_5, fast_img_5,
                                 mask_post]
                    for _i, _stim in enumerate(vis_pool):
                        _stim.image = vis_files[_i]
                        _stim.contrast = vis_contrast if _i in vis_img_idx else 1.0
                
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
                
                # has a Component requested the Routine to end?
                if not continueRoutine:
                    fixation.forceEnded = routineForceEnded = True
                # has the Routine been forcibly ended?
                if fixation.forceEnded or routineForceEnded:
                    break
                # has every Component finished?
                continueRoutine = False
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
            # Run 'End Routine' code from bids_fix_cross
            
            bids.mark_offset(fix_cross)
            # the Routine "fixation" was not non-slip safe, so reset the non-slip timer
            routineTimer.reset()
            
            # --- Prepare to start Routine "fast_seq_visible" ---
            # create an object to store info about Routine fast_seq_visible
            fast_seq_visible = data.Routine(
                name='fast_seq_visible',
                components=[vis_seq_keepalive],
            )
            fast_seq_visible.status = NOT_STARTED
            continueRoutine = True
            # update component parameters for each repeat
            # Run 'Begin Routine' code from run_visible_seq
            vis_n_mask = n_frames(mask_dur)
            vis_n_img = n_frames(fast_img_dur)
            vis_trig_mask = trigger_dict["mask presentation"]
            vis_trig_imgs = [image_num_trg_1, image_num_trg_2, image_num_trg_3,
                             image_num_trg_4, image_num_trg_5]
            
            vis_events = []
            for _k in range(5):
                vis_events.append(dict(stim=vis_pool[2 * _k], n=vis_n_mask, trig=vis_trig_mask,
                                       file=vis_files[2 * _k], kind="mask_fast",
                                       label="fast_mask_pres", pos=_k + 1))
                vis_events.append(dict(stim=vis_pool[2 * _k + 1], n=vis_n_img, trig=vis_trig_imgs[_k],
                                       file=vis_files[2 * _k + 1], kind="image_fast",
                                       label="fast_img_pres", pos=_k + 1))
            if mask_dur_end_vis > 0:
                vis_events.append(dict(stim=vis_pool[10], n=n_frames(mask_dur_end_vis), trig=vis_trig_mask,
                                       file=vis_files[10], kind="mask_fast_post",
                                       label="fast_mask_pres_after", pos=None))
            # one blank frame: its flip time is the offset of the last mask
            vis_events.append(dict(stim=None, n=1, trig=None, file=None,
                                   kind="blank", label="blank_after_seq", pos=None))
            
            vis_i = 0       # index of the event currently on screen
            vis_frame = 0   # frames already drawn for that event
            vis_trial = int(fs_trial) - 1
            
            def _vis_fire(ev):
                """Runs right after the flip that shows `ev`: timestamp + trigger."""
                ev['trig_abs'] = bids.now()
                if ev['trig'] is not None:
                    try:
                        send_trigger(int(ev['trig']))
                    except Exception as e:
                        print(f"[trigger] send failed for {ev['trig']}: {e}")
                    bids._record_trigger(int(ev['trig']), ev['trig_abs'],
                                         label=ev['label'], trial_num=vis_trial)
            # store start times for fast_seq_visible
            fast_seq_visible.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
            fast_seq_visible.tStart = globalClock.getTime(format='float')
            fast_seq_visible.status = STARTED
            thisExp.addData('fast_seq_visible.started', fast_seq_visible.tStart)
            fast_seq_visible.maxDuration = None
            # keep track of which components have finished
            fast_seq_visibleComponents = fast_seq_visible.components
            for thisComponent in fast_seq_visible.components:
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
            
            # --- Run Routine "fast_seq_visible" ---
            thisExp.currentRoutine = fast_seq_visible
            fast_seq_visible.forceEnded = routineForceEnded = not continueRoutine
            while continueRoutine:
                # if trial has changed, end Routine now
                if hasattr(thisFast_sequences_outer_loop, 'status') and thisFast_sequences_outer_loop.status == STOPPING:
                    continueRoutine = False
                # get current time
                t = routineTimer.getTime()
                tThisFlip = win.getFutureFlipTime(clock=routineTimer)
                tThisFlipGlobal = win.getFutureFlipTime(clock=None)
                frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
                # update/draw components on each frame
                # Run 'Each Frame' code from run_visible_seq
                if vis_i < len(vis_events):
                    _ev = vis_events[vis_i]
                    if vis_frame == 0:
                        win.timeOnFlip(_ev, 'onset_abs')   # globalClock time of the flip
                        win.callOnFlip(_vis_fire, _ev)
                    if _ev['stim'] is not None:
                        _ev['stim'].draw()
                    vis_frame += 1
                    if vis_frame >= _ev['n']:
                        vis_i += 1
                        vis_frame = 0
                else:
                    continueRoutine = False   # blank frame already flipped; end without another flip
                
                # *vis_seq_keepalive* updates
                
                # if vis_seq_keepalive is starting this frame...
                if vis_seq_keepalive.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    vis_seq_keepalive.frameNStart = frameN  # exact frame index
                    vis_seq_keepalive.tStart = t  # local t and not account for scr refresh
                    vis_seq_keepalive.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(vis_seq_keepalive, 'tStartRefresh')  # time at next scr refresh
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'vis_seq_keepalive.started')
                    # update status
                    vis_seq_keepalive.status = STARTED
                    vis_seq_keepalive.setAutoDraw(True)
                
                # if vis_seq_keepalive is active this frame...
                if vis_seq_keepalive.status == STARTED:
                    # update params
                    pass
                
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
                        currentRoutine=fast_seq_visible,
                    )
                    # skip the frame we paused on
                    continue
                
                # has a Component requested the Routine to end?
                if not continueRoutine:
                    fast_seq_visible.forceEnded = routineForceEnded = True
                # has the Routine been forcibly ended?
                if fast_seq_visible.forceEnded or routineForceEnded:
                    break
                # has every Component finished?
                continueRoutine = False
                for thisComponent in fast_seq_visible.components:
                    if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                        continueRoutine = True
                        break  # at least one component has not yet finished
                
                # refresh the screen
                if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                    win.flip()
            
            # --- Ending Routine "fast_seq_visible" ---
            for thisComponent in fast_seq_visible.components:
                if hasattr(thisComponent, "setAutoDraw"):
                    thisComponent.setAutoDraw(False)
            # store stop times for fast_seq_visible
            fast_seq_visible.tStop = globalClock.getTime(format='float')
            fast_seq_visible.tStopRefresh = tThisFlipGlobal
            thisExp.addData('fast_seq_visible.stopped', fast_seq_visible.tStop)
            # Run 'End Routine' code from run_visible_seq
            # Real on-screen duration = flip time of the next event - own flip time.
            for _i, _ev in enumerate(vis_events[:-1]):
                _t_on = _ev.get('onset_abs')
                _t_off = vis_events[_i + 1].get('onset_abs')
                if _t_on is None or _t_off is None:
                    continue   # routine aborted (escape)
                _n_shown = int(round((_t_off - _t_on) / frameDur))
                _row = {"onset": bids._rel(_t_on), "duration": _t_off - _t_on,
                        "type_of_stimulus": _ev['kind'], "component_label": _ev['label'],
                        "trial_num": vis_trial, "seq_position": _ev['pos'],
                        "stim_file": _ev['file'],
                        "n_frames_requested": _ev['n'], "n_frames_shown": _n_shown,
                        "contrast": _ev['stim'].contrast}
                _row.update(bids.defaults)
                if _ev['trig'] is not None and _ev.get('trig_abs') is not None:
                    bids._attach_trigger(_row, int(_ev['trig']), _ev['trig_abs'])
                bids.rows.append(_row)
                if _n_shown != _ev['n']:
                    log(f"[timing] visible seq {vis_trial} {_ev['label']} pos={_ev['pos']}: "
                        f"{_n_shown} frames shown, {_ev['n']} requested")
            
            # the Routine "fast_seq_visible" was not non-slip safe, so reset the non-slip timer
            routineTimer.reset()
            
            # --- Prepare to start Routine "question_fastseq" ---
            # create an object to store info about Routine question_fastseq
            question_fastseq = data.Routine(
                name='question_fastseq',
                components=[question_fastseq_text, key_resp_2, image_quest_fastseq, slider],
            )
            question_fastseq.status = NOT_STARTED
            continueRoutine = True
            # update component parameters for each repeat
            # Run 'Begin Routine' code from set_question_fastseq_text
            if language == "english":
                question_fastseq_text.text = (
                    "Which position did this image appear in? "
                    "Use the left and right keys to move the slider, "
                    "then press the upper (red) key to confirm your response.")
            elif language == "german":
                question_fastseq_text.text = (
                    "An welcher Position ist dieses Bild erschienen? "
                    "Bewegen Sie den Schieberegler mit der linken und rechten Taste "
                    "und bestätigen Sie Ihre Antwort mit der oberen (roten) Taste.")
            elif language == "french":
                question_fastseq_text.text = (
                    "À quelle position cette image est-elle apparue ? "
                    "Déplacez le curseur avec les touches gauche et droite, "
                    "puis appuyez sur la touche du haut (rouge) pour valider votre réponse.")
            # create starting attributes for key_resp_2
            key_resp_2.keys = []
            key_resp_2.rt = []
            _key_resp_2_allKeys = []
            image_quest_fastseq.setImage(prompt_image)
            # Run 'Begin Routine' code from slider_keys
            
            slider.markerPos = 3
            
            slider_keys_done = 0
            slider_n_moves = 0
            fastseq_rt = None
            confirm_t = None                 # routine time when the choice was confirmed
            confirm_dur = 0.2              # feedback duration in s
            default_marker_color = 'black'     
            confirm_marker_color = 'blue'
            slider.markerColor = default_marker_color
            slider.reset()
            # Run 'Begin Routine' code from set_trigger_prompt_response
            key_resp_2.keys = None
            response_trigger_sent = False
            
            # store start times for question_fastseq
            question_fastseq.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
            question_fastseq.tStart = globalClock.getTime(format='float')
            question_fastseq.status = STARTED
            thisExp.addData('question_fastseq.started', question_fastseq.tStart)
            question_fastseq.maxDuration = None
            # keep track of which components have finished
            question_fastseqComponents = question_fastseq.components
            for thisComponent in question_fastseq.components:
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
            
            # --- Run Routine "question_fastseq" ---
            thisExp.currentRoutine = question_fastseq
            question_fastseq.forceEnded = routineForceEnded = not continueRoutine
            while continueRoutine:
                # if trial has changed, end Routine now
                if hasattr(thisFast_sequences_outer_loop, 'status') and thisFast_sequences_outer_loop.status == STOPPING:
                    continueRoutine = False
                # get current time
                t = routineTimer.getTime()
                tThisFlip = win.getFutureFlipTime(clock=routineTimer)
                tThisFlipGlobal = win.getFutureFlipTime(clock=None)
                frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
                # update/draw components on each frame
                # Run 'Each Frame' code from set_trigger_prompt_question
                if frameN == 0:
                    bids.trigger(trigger_dict["prompt_question_vis"], stim=question_fastseq_text, label="prompt_fast_seq")
                
                
                # *question_fastseq_text* updates
                
                # if question_fastseq_text is starting this frame...
                if question_fastseq_text.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    question_fastseq_text.frameNStart = frameN  # exact frame index
                    question_fastseq_text.tStart = t  # local t and not account for scr refresh
                    question_fastseq_text.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(question_fastseq_text, 'tStartRefresh')  # time at next scr refresh
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'question_fastseq_text.started')
                    # update status
                    question_fastseq_text.status = STARTED
                    question_fastseq_text.setAutoDraw(True)
                
                # if question_fastseq_text is active this frame...
                if question_fastseq_text.status == STARTED:
                    # update params
                    pass
                
                # *key_resp_2* updates
                waitOnFlip = False
                
                # if key_resp_2 is starting this frame...
                if key_resp_2.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    key_resp_2.frameNStart = frameN  # exact frame index
                    key_resp_2.tStart = t  # local t and not account for scr refresh
                    key_resp_2.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(key_resp_2, 'tStartRefresh')  # time at next scr refresh
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'key_resp_2.started')
                    # update status
                    key_resp_2.status = STARTED
                    # keyboard checking is just starting
                    waitOnFlip = True
                    win.callOnFlip(key_resp_2.clock.reset)  # t=0 on next screen flip
                    win.callOnFlip(key_resp_2.clearEvents, eventType='keyboard')  # clear events on next screen flip
                if key_resp_2.status == STARTED and not waitOnFlip:
                    theseKeys = key_resp_2.getKeys(keyList=[left_key, right_key, up_key], ignoreKeys=["escape"], waitRelease=True)
                    _key_resp_2_allKeys.extend(theseKeys)
                    if len(_key_resp_2_allKeys):
                        key_resp_2.keys = [key.name for key in _key_resp_2_allKeys]  # storing all keys
                        key_resp_2.rt = [key.rt for key in _key_resp_2_allKeys]
                        key_resp_2.duration = [key.duration for key in _key_resp_2_allKeys]
                
                # *image_quest_fastseq* updates
                
                # if image_quest_fastseq is starting this frame...
                if image_quest_fastseq.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    image_quest_fastseq.frameNStart = frameN  # exact frame index
                    image_quest_fastseq.tStart = t  # local t and not account for scr refresh
                    image_quest_fastseq.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(image_quest_fastseq, 'tStartRefresh')  # time at next scr refresh
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'image_quest_fastseq.started')
                    # update status
                    image_quest_fastseq.status = STARTED
                    image_quest_fastseq.setAutoDraw(True)
                
                # if image_quest_fastseq is active this frame...
                if image_quest_fastseq.status == STARTED:
                    # update params
                    pass
                # Run 'Each Frame' code from bids_question_presentation
                
                
                bids.schedule_onset(question_fastseq_text,
                                        type_of_stimulus="probe_question_fast",
                                        component_label="fast_question_pres",
                trial_num = int(fs_trial) - 1)
                
                # Run 'Each Frame' code from slider_keys
                if confirm_t is None:
                    keys_now = key_resp_2.keys if isinstance(key_resp_2.keys, list) else []
                    for i in range(slider_keys_done, len(keys_now)):
                        key = keys_now[i]
                        if key == left_key:
                            slider.markerPos = max(1, slider.markerPos - 1)
                            slider_n_moves += 1
                        elif key == right_key:
                            slider.markerPos = min(5, slider.markerPos + 1)
                            slider_n_moves += 1
                        elif key == up_key:
                            fastseq_rt = key_resp_2.rt[i]                  # keyboard timestamp of the up press
                            slider.recordRating(slider.markerPos, rt=fastseq_rt)
                            slider.markerColor = confirm_marker_color      # visual confirmation
                            confirm_t = t                                  # start feedback period
                            break
                    slider_keys_done = len(keys_now)
                elif t - confirm_t >= confirm_dur:
                    continueRoutine = False
                
                # *slider* updates
                
                # if slider is starting this frame...
                if slider.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    slider.frameNStart = frameN  # exact frame index
                    slider.tStart = t  # local t and not account for scr refresh
                    slider.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(slider, 'tStartRefresh')  # time at next scr refresh
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'slider.started')
                    # update status
                    slider.status = STARTED
                    slider.setAutoDraw(True)
                
                # if slider is active this frame...
                if slider.status == STARTED:
                    # update params
                    pass
                # Run 'Each Frame' code from set_trigger_prompt_response
                if slider.getRating() is not None and not response_trigger_sent:
                    bids.trigger(trigger_dict["prompt_response"], on_flip=False)
                    response_trigger_sent = True
                    core.wait(0.005)
                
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
                        currentRoutine=question_fastseq,
                    )
                    # skip the frame we paused on
                    continue
                
                # has a Component requested the Routine to end?
                if not continueRoutine:
                    question_fastseq.forceEnded = routineForceEnded = True
                # has the Routine been forcibly ended?
                if question_fastseq.forceEnded or routineForceEnded:
                    break
                # has every Component finished?
                continueRoutine = False
                for thisComponent in question_fastseq.components:
                    if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                        continueRoutine = True
                        break  # at least one component has not yet finished
                
                # refresh the screen
                if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                    win.flip()
            
            # --- Ending Routine "question_fastseq" ---
            for thisComponent in question_fastseq.components:
                if hasattr(thisComponent, "setAutoDraw"):
                    thisComponent.setAutoDraw(False)
            # store stop times for question_fastseq
            question_fastseq.tStop = globalClock.getTime(format='float')
            question_fastseq.tStopRefresh = tThisFlipGlobal
            thisExp.addData('question_fastseq.stopped', question_fastseq.tStop)
            # check responses
            if key_resp_2.keys in ['', [], None]:  # No response was made
                key_resp_2.keys = None
            fast_sequences_outer_loop.addData('key_resp_2.keys',key_resp_2.keys)
            if key_resp_2.keys != None:  # we had a response
                fast_sequences_outer_loop.addData('key_resp_2.rt', key_resp_2.rt)
                fast_sequences_outer_loop.addData('key_resp_2.duration', key_resp_2.duration)
            # Run 'End Routine' code from bids_question_presentation
            
            bids.mark_offset(question_fastseq_text)
            # Run 'End Routine' code from slider_keys
            thisExp.addData('fastseq_response', slider.getRating())
            thisExp.addData('fastseq_rt', fastseq_rt)
            thisExp.addData('fastseq_correct', int(slider.getRating() == probe_position))
            thisExp.addData('fastseq_n_moves', slider_n_moves)
            
            fastseq_correct_vis = int(slider.getRating() == probe_position)
            
            print("\ncorrect? visible: ", bool(fastseq_correct_vis), "\n")
            
            fastseq_n_correct_vis += fastseq_correct_vis
            fastseq_n_trials_vis += 1
            
            
            fast_sequences_outer_loop.addData('slider.response', slider.getRating())
            fast_sequences_outer_loop.addData('slider.rt', slider.getRT())
            # Run 'End Routine' code from bids_fastseq_response
            
            if slider.getRating() is not None:
                bids.add_instant(
                "fastseq_resp",
                #trial_type = "fast_seq",
                trial_num=int(fs_trial) - 1,
                response=(slider.getRating() if slider.getRating() is not None else "m"),
                response_time=(fastseq_rt if fastseq_rt is not None else None),
                correct=(int(probe_position)==slider.getRating()),
                expected_response = probe_position,
            component_label="slider_login" 
            )
            
                
            
            # the Routine "question_fastseq" was not non-slip safe, so reset the non-slip timer
            routineTimer.reset()
            # mark thisFast_sequences_outer_loop as finished
            if hasattr(thisFast_sequences_outer_loop, 'status'):
                thisFast_sequences_outer_loop.status = FINISHED
            # if awaiting a pause, pause now
            if fast_sequences_outer_loop.status == PAUSED:
                thisExp.status = PAUSED
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[globalClock], 
                )
                # once done pausing, restore running status
                fast_sequences_outer_loop.status = STARTED
            thisExp.nextEntry()
            
        # completed 1.0 repeats of 'fast_sequences_outer_loop'
        fast_sequences_outer_loop.status = FINISHED
        
        if thisSession is not None:
            # if running in a Session with a Liaison client, send data up to now
            thisSession.sendExperimentData()
        # mark thisFast_sequences_pair_loop as finished
        if hasattr(thisFast_sequences_pair_loop, 'status'):
            thisFast_sequences_pair_loop.status = FINISHED
        # if awaiting a pause, pause now
        if fast_sequences_pair_loop.status == PAUSED:
            thisExp.status = PAUSED
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[globalClock], 
            )
            # once done pausing, restore running status
            fast_sequences_pair_loop.status = STARTED
    # completed fs_n_pairs repeats of 'fast_sequences_pair_loop'
    fast_sequences_pair_loop.status = FINISHED
    
    
    # --- Prepare to start Routine "end_instruction" ---
    # create an object to store info about Routine end_instruction
    end_instruction = data.Routine(
        name='end_instruction',
        components=[instruction_part7, continue_button_8],
    )
    end_instruction.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # Run 'Begin Routine' code from set_trigger_end
    end_trig = trigger_dict["start/end"]
    # Run 'Begin Routine' code from instruction_part7_text
    if language == "english": 
        instruction_part7.text = (
        "You finished the last task block. Good job!\n"
        "Press any key to end this part of the experiment. "
        )
    
    if language == "german": 
        instruction_part7.text = (
        "Sie haben den letzten Aufgabenblock abgeschlossen. Gut gemacht!\n"
        "Drücken Sie eine beliebige Taste, um diesen Teil des Experiments zu beenden." )
    
    if language == "french":
        instruction_part7.text = (
        "Vous avez terminé la dernière partie des exercices. Bravo!\n"
        "Appuyez sur une touche pour terminer cette partie de l'expérience. "
    )
    # Run 'Begin Routine' code from feedback_visible
    fastseq_accuracy = fastseq_n_correct / fastseq_n_trials * 100
    print(f"\nSubliminal fast sequences (old/new):")
    print(f"Correct trials: {fastseq_n_correct}/{fastseq_n_trials}")
    print(f"Accuracy: {fastseq_accuracy:.2f}%\n")
    
    
    fastseq_accuracy_vis = fastseq_n_correct_vis / fastseq_n_trials_vis * 100
    
    print(f"\nVisible fast sequences:")
    print(f"Correct trials: {fastseq_n_correct_vis}/{fastseq_n_trials_vis}")
    print(f"Accuracy: {fastseq_accuracy_vis:.2f}%\n")
    # create starting attributes for continue_button_8
    continue_button_8.keys = []
    continue_button_8.rt = []
    _continue_button_8_allKeys = []
    # allowedKeys looks like a variable, so make sure it exists locally
    if 'allowed_keys' in globals():
        allowed_keys = globals()['allowed_keys']
    # store start times for end_instruction
    end_instruction.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    end_instruction.tStart = globalClock.getTime(format='float')
    end_instruction.status = STARTED
    thisExp.addData('end_instruction.started', end_instruction.tStart)
    end_instruction.maxDuration = None
    # keep track of which components have finished
    end_instructionComponents = end_instruction.components
    for thisComponent in end_instruction.components:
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
    
    # --- Run Routine "end_instruction" ---
    thisExp.currentRoutine = end_instruction
    end_instruction.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        # Run 'Each Frame' code from set_trigger_end
        if frameN == 0:
            bids.trigger(end_trig, stim=instruction_part7, label="end_fast_seq")
        
        # Run 'Each Frame' code from bids_instruc_7
        bids.schedule_onset(instruction_part7,
                                type_of_stimulus="instructions",
                                component_label="instruction_part7")
        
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
        
        # *continue_button_8* updates
        waitOnFlip = False
        
        # if continue_button_8 is starting this frame...
        if continue_button_8.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            continue_button_8.frameNStart = frameN  # exact frame index
            continue_button_8.tStart = t  # local t and not account for scr refresh
            continue_button_8.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(continue_button_8, 'tStartRefresh')  # time at next scr refresh
            # add timestamp to datafile
            thisExp.timestampOnFlip(win, 'continue_button_8.started')
            # update status
            continue_button_8.status = STARTED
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
            win.callOnFlip(continue_button_8.clock.reset)  # t=0 on next screen flip
            win.callOnFlip(continue_button_8.clearEvents, eventType='keyboard')  # clear events on next screen flip
        if continue_button_8.status == STARTED and not waitOnFlip:
            theseKeys = continue_button_8.getKeys(keyList=list(allowed_keys), ignoreKeys=["escape"], waitRelease=True)
            _continue_button_8_allKeys.extend(theseKeys)
            if len(_continue_button_8_allKeys):
                continue_button_8.keys = _continue_button_8_allKeys[-1].name  # just the last key pressed
                continue_button_8.rt = _continue_button_8_allKeys[-1].rt
                continue_button_8.duration = _continue_button_8_allKeys[-1].duration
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
                currentRoutine=end_instruction,
            )
            # skip the frame we paused on
            continue
        
        # has a Component requested the Routine to end?
        if not continueRoutine:
            end_instruction.forceEnded = routineForceEnded = True
        # has the Routine been forcibly ended?
        if end_instruction.forceEnded or routineForceEnded:
            break
        # has every Component finished?
        continueRoutine = False
        for thisComponent in end_instruction.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "end_instruction" ---
    for thisComponent in end_instruction.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for end_instruction
    end_instruction.tStop = globalClock.getTime(format='float')
    end_instruction.tStopRefresh = tThisFlipGlobal
    thisExp.addData('end_instruction.stopped', end_instruction.tStop)
    # Run 'End Routine' code from bids_instruc_7
    bids.mark_offset(instruction_part7) 
    # check responses
    if continue_button_8.keys in ['', [], None]:  # No response was made
        continue_button_8.keys = None
    thisExp.addData('continue_button_8.keys',continue_button_8.keys)
    if continue_button_8.keys != None:  # we had a response
        thisExp.addData('continue_button_8.rt', continue_button_8.rt)
        thisExp.addData('continue_button_8.duration', continue_button_8.duration)
    thisExp.nextEntry()
    # the Routine "end_instruction" was not non-slip safe, so reset the non-slip timer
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
