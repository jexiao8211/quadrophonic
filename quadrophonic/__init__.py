"""
Event Detection Pipeline

A modular pipeline system for pose estimation, postprocessing, and event extraction.
"""

from quadrophonic.pipeline import (
    EventDetectionPipeline,
    PoseEstimator,
    Postprocessor,
    EventExtractor,
    SoundScapeGenerator
)

from quadrophonic.pose_estimators import (
    DeepLabCutPoseEstimator
)

from quadrophonic.postprocessors import (
    RelativePawPositionPostprocessor,
    ErrorPostprocessor
)

from quadrophonic.event_extractors import (
    ZeniExtractor
)

from quadrophonic.soundscape_gen import (
    SoundScapeFromConfig,
    SoundScapeAuto
)

from quadrophonic.vis import (
    plot_bodyparts_position
)

__all__ = [
    'EventDetectionPipeline',
    'PoseEstimator',
    'Postprocessor',
    'EventExtractor',

    'DeepLabCutPoseEstimator',

    'RelativePawPositionPostprocessor',
    'ErrorPostprocessor',

    'ZeniExtractor',

    'SoundScapeFromConfig',
    'SoundScapeAuto',

    'plot_bodyparts_position'
]

