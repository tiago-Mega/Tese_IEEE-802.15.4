# Copyright 2020 Free Software Foundation, Inc.
#
# This file is part of GNU Radio
#
# SPDX-License-Identifier: GPL-3.0-or-later
#

########################################################################
# Check if there is C++ code at all
########################################################################
if(NOT ieee802_15_4_Nova_sources)
    MESSAGE(STATUS "No C++ sources... skipping python bindings")
    return()
endif(NOT ieee802_15_4_Nova_sources)

########################################################################
# Check for pygccxml
########################################################################
GR_PYTHON_CHECK_MODULE_RAW(
    "pygccxml"
    "import pygccxml"
    PYGCCXML_FOUND
    )

include(GrPybind)

########################################################################
# Python Bindings
########################################################################

list(APPEND ieee802_15_4_Nova_python_files
    clock_recovery_pp_ff_python.cc
    preamble_sink_pp_python.cc python_bindings.cc)

GR_PYBIND_MAKE_OOT(ieee802_15_4_Nova
   ../../..
   gr::ieee802_15_4_Nova
   "${ieee802_15_4_Nova_python_files}")

# copy bindings extension for use in QA test module
add_custom_command(TARGET ieee802_15_4_Nova_python POST_BUILD
    COMMAND ${CMAKE_COMMAND} -E copy $<TARGET_FILE:ieee802_15_4_Nova_python>
    ${PROJECT_BINARY_DIR}/test_modules/gnuradio/ieee802_15_4_Nova/
)

install(TARGETS ieee802_15_4_Nova_python DESTINATION ${GR_PYTHON_DIR}/gnuradio/ieee802_15_4_Nova COMPONENT pythonapi)
