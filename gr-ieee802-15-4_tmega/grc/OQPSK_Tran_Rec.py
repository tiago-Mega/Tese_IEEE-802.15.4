#!/usr/bin/env python3
# -*- coding: utf-8 -*-

#
# SPDX-License-Identifier: GPL-3.0
#
# GNU Radio Python Flow Graph
# Title: NUAND_Flowgraph_3.0
# Author: Tiago Mega
# GNU Radio version: 3.10.9.2

from PyQt5 import Qt
from gnuradio import qtgui
import os
import sys
sys.path.append(os.environ.get('GRC_HIER_PATH', os.path.expanduser('~/.grc_gnuradio')))

from PyQt5 import QtCore
from adv_ieee802_15_4_oqpsk_phy import adv_ieee802_15_4_oqpsk_phy  # grc-generated hier_block
from gnuradio import blocks
import pmt
from gnuradio import gr
from gnuradio.filter import firdes
from gnuradio.fft import window
import signal
from PyQt5 import Qt
from argparse import ArgumentParser
from gnuradio.eng_arg import eng_float, intx
from gnuradio import eng_notation
from ieee802_15_4_oqpsk_phy_padded2 import ieee802_15_4_oqpsk_phy_padded2  # grc-generated hier_block
import OQPSK_Tran_Rec_filename_module as filename_module  # embedded python module
import bladeRF
import time
import foo
import ieee802_15_4



class OQPSK_Tran_Rec(gr.top_block, Qt.QWidget):

    def __init__(self):
        gr.top_block.__init__(self, "NUAND_Flowgraph_3.0", catch_exceptions=True)
        Qt.QWidget.__init__(self)
        self.setWindowTitle("NUAND_Flowgraph_3.0")
        qtgui.util.check_set_qss()
        try:
            self.setWindowIcon(Qt.QIcon.fromTheme('gnuradio-grc'))
        except BaseException as exc:
            print(f"Qt GUI: Could not set Icon: {str(exc)}", file=sys.stderr)
        self.top_scroll_layout = Qt.QVBoxLayout()
        self.setLayout(self.top_scroll_layout)
        self.top_scroll = Qt.QScrollArea()
        self.top_scroll.setFrameStyle(Qt.QFrame.NoFrame)
        self.top_scroll_layout.addWidget(self.top_scroll)
        self.top_scroll.setWidgetResizable(True)
        self.top_widget = Qt.QWidget()
        self.top_scroll.setWidget(self.top_widget)
        self.top_layout = Qt.QVBoxLayout(self.top_widget)
        self.top_grid_layout = Qt.QGridLayout()
        self.top_layout.addLayout(self.top_grid_layout)

        self.settings = Qt.QSettings("GNU Radio", "OQPSK_Tran_Rec")

        try:
            geometry = self.settings.value("geometry")
            if geometry:
                self.restoreGeometry(geometry)
        except BaseException as exc:
            print(f"Qt GUI: Could not restore geometry: {str(exc)}", file=sys.stderr)

        ##################################################
        # Variables
        ##################################################
        self.samp_rate = samp_rate = 4000000
        self.rf_gain_source = rf_gain_source = 10
        self.rf_gain_sink = rf_gain_sink = 0
        self.freq = freq = 2.45e9
        self.filename = filename = filename_module.next_name("tx_rx_padded_802154")

        ##################################################
        # Blocks
        ##################################################

        self._rf_gain_source_range = qtgui.Range(0, 60, 1, 10, 200)
        self._rf_gain_source_win = qtgui.RangeWidget(self._rf_gain_source_range, self.set_rf_gain_source, "RF gain source", "counter_slider", float, QtCore.Qt.Horizontal)
        self.top_layout.addWidget(self._rf_gain_source_win)
        self._rf_gain_sink_range = qtgui.Range(0, 60, 1, 0, 200)
        self._rf_gain_sink_win = qtgui.RangeWidget(self._rf_gain_sink_range, self.set_rf_gain_sink, "RF gain sink", "counter_slider", float, QtCore.Qt.Horizontal)
        self.top_layout.addWidget(self._rf_gain_sink_win)
        self.ieee802_15_4_oqpsk_phy_padded2_0 = ieee802_15_4_oqpsk_phy_padded2()
        self.ieee802_15_4_mac_0 = ieee802_15_4.mac(False,0x8841,0,0x0002,0xffff,0x0022)
        self.foo_wireshark_connector_0 = foo.wireshark_connector(195, False)
        self.blocks_null_source_0 = blocks.null_source(gr.sizeof_gr_complex*1)
        self.blocks_null_sink_1 = blocks.null_sink(gr.sizeof_gr_complex*1)
        self.blocks_message_strobe_0 = blocks.message_strobe(pmt.cons(pmt.PMT_NIL, pmt.init_u8vector(30, [0x3f, 0x63] + [0]*28)), 1000)
        self.blocks_file_sink_0_0 = blocks.file_sink(gr.sizeof_char*1, filename, False)
        self.blocks_file_sink_0_0.set_unbuffered(True)
        self.bladeRF_source_0 = bladeRF.source(
            args="numchan=" + str(1)
                 + ",metadata=" + 'False'
                 + ",bladerf=" +  str('0')
                 + ",verbosity=" + 'debug'
                 + ",feature=" + 'default'
                 + ",sample_format=" + '16bit'
                 + ",fpga=" + str('')
                 + ",fpga-reload=" + 'False'
                 + ",use_ref_clk=" + 'False'
                 + ",ref_clk=" + str(int(10e6))
                 + ",buflen=" + str(int(4096))
                 + ",buffers=" + str(int(512))
                 + ",in_clk=" + 'ONBOARD'
                 + ",out_clk=" + str(False)
                 + ",use_dac=" + 'False'
                 + ",dac=" + str(10000)
                 + ",xb200=" + 'none'
                 + ",tamer=" + 'internal'
                 + ",sampling=" + 'internal'
                 + ",lpf_mode="+'disabled'
                 + ",smb="+str(int(0))
                 + ",dc_calibration="+'LPF_TUNING'
                 + ",trigger0="+'False'
                 + ",trigger_role0="+'master'
                 + ",trigger_signal0="+'J51_1'
                 + ",trigger1="+'False'
                 + ",trigger_role1="+'master'
                 + ",trigger_signal1="+'J51_1'
                 + ",bias_tee0="+'True'
                 + ",bias_tee1="+'False'


        )
        self.bladeRF_source_0.set_sample_rate(samp_rate)
        self.bladeRF_source_0.set_center_freq(freq,0)
        self.bladeRF_source_0.set_bandwidth(2e6,0)
        self.bladeRF_source_0.set_dc_offset_mode(0, 0)
        self.bladeRF_source_0.set_iq_balance_mode(0, 0)
        self.bladeRF_source_0.set_gain_mode(False, 0)
        self.bladeRF_source_0.set_gain(10, 0)
        self.bladeRF_source_0.set_if_gain(20, 0)
        self.bladeRF_sink_0 = bladeRF.sink(
            args="numchan=" + str(1)
                 + ",metadata=" + 'False'
                 + ",bladerf=" +  str('0')
                 + ",verbosity=" + 'debug'
                 + ",feature=" + 'default'
                 + ",sample_format=" + '16bit'
                 + ",fpga=" + str('')
                 + ",fpga-reload=" + 'False'
                 + ",use_ref_clk=" + 'False'
                 + ",ref_clk=" + str(int(10e6))
                 + ",buflen=" + str(int(4096))
                 + ",buffers=" + str(int(512))
                 + ",in_clk=" + 'ONBOARD'
                 + ",out_clk=" + str(False)
                 + ",use_dac=" + 'False'
                 + ",dac=" + str(10000)
                 + ",xb200=" + 'none'
                 + ",tamer=" + 'internal'
                 + ",sampling=" + 'internal'
                 + ",lpf_mode="+'disabled'
                 + ",smb="+str(int(0))
                 + ",dc_calibration="+'LPF_TUNING'
                 + ",trigger0="+'False'
                 + ",trigger_role0="+'master'
                 + ",trigger_signal0="+'J51_1'
                 + ",trigger1="+'False'
                 + ",trigger_role1="+'master'
                 + ",trigger_signal1="+'J51_1'
                 + ",bias_tee0="+'True'
                 + ",bias_tee1="+'False'


        )
        self.bladeRF_sink_0.set_sample_rate(samp_rate)
        self.bladeRF_sink_0.set_center_freq(freq,0)
        self.bladeRF_sink_0.set_bandwidth(2e6,0)
        self.bladeRF_sink_0.set_gain(1, 0)
        self.bladeRF_sink_0.set_if_gain(20, 0)
        self.adv_ieee802_15_4_oqpsk_phy_0 = adv_ieee802_15_4_oqpsk_phy()


        ##################################################
        # Connections
        ##################################################
        self.msg_connect((self.adv_ieee802_15_4_oqpsk_phy_0, 'rxout'), (self.foo_wireshark_connector_0, 'in'))
        self.msg_connect((self.blocks_message_strobe_0, 'strobe'), (self.ieee802_15_4_mac_0, 'app in'))
        self.msg_connect((self.ieee802_15_4_mac_0, 'app out'), (self.ieee802_15_4_oqpsk_phy_padded2_0, 'txin'))
        self.connect((self.adv_ieee802_15_4_oqpsk_phy_0, 0), (self.blocks_null_sink_1, 0))
        self.connect((self.bladeRF_source_0, 0), (self.adv_ieee802_15_4_oqpsk_phy_0, 0))
        self.connect((self.blocks_null_source_0, 0), (self.ieee802_15_4_oqpsk_phy_padded2_0, 0))
        self.connect((self.foo_wireshark_connector_0, 0), (self.blocks_file_sink_0_0, 0))
        self.connect((self.ieee802_15_4_oqpsk_phy_padded2_0, 0), (self.bladeRF_sink_0, 0))


    def closeEvent(self, event):
        self.settings = Qt.QSettings("GNU Radio", "OQPSK_Tran_Rec")
        self.settings.setValue("geometry", self.saveGeometry())
        self.stop()
        self.wait()

        event.accept()

    def get_samp_rate(self):
        return self.samp_rate

    def set_samp_rate(self, samp_rate):
        self.samp_rate = samp_rate
        self.bladeRF_source_0.set_sample_rate(self.samp_rate)
        self.bladeRF_sink_0.set_sample_rate(self.samp_rate)

    def get_rf_gain_source(self):
        return self.rf_gain_source

    def set_rf_gain_source(self, rf_gain_source):
        self.rf_gain_source = rf_gain_source

    def get_rf_gain_sink(self):
        return self.rf_gain_sink

    def set_rf_gain_sink(self, rf_gain_sink):
        self.rf_gain_sink = rf_gain_sink

    def get_freq(self):
        return self.freq

    def set_freq(self, freq):
        self.freq = freq
        self.bladeRF_source_0.set_center_freq(self.freq, 0)
        self.bladeRF_sink_0.set_center_freq(self.freq, 0)

    def get_filename(self):
        return self.filename

    def set_filename(self, filename):
        self.filename = filename
        self.blocks_file_sink_0_0.open(self.filename)




def main(top_block_cls=OQPSK_Tran_Rec, options=None):

    qapp = Qt.QApplication(sys.argv)

    tb = top_block_cls()

    tb.start()

    tb.show()

    def sig_handler(sig=None, frame=None):
        tb.stop()
        tb.wait()

        Qt.QApplication.quit()

    signal.signal(signal.SIGINT, sig_handler)
    signal.signal(signal.SIGTERM, sig_handler)

    timer = Qt.QTimer()
    timer.start(500)
    timer.timeout.connect(lambda: None)

    qapp.exec_()

if __name__ == '__main__':
    main()
