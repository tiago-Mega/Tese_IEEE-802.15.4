#!/usr/bin/env python3
# -*- coding: utf-8 -*-

#
# SPDX-License-Identifier: GPL-3.0
#
# GNU Radio Python Flow Graph
# Title: IEEE 802.15.4 Transceiver using OQPSK PHY, Preamble Isolation and DNA
# GNU Radio version: 3.10.9.2

from PyQt5 import Qt
from gnuradio import qtgui
import os
import sys
sys.path.append(os.environ.get('GRC_HIER_PATH', os.path.expanduser('~/.grc_gnuradio')))

from PyQt5 import QtCore
from PyQt5.QtCore import QObject, pyqtSlot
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
from ieee802_15_4_oqpsk_phy_preamble_grt2 import ieee802_15_4_oqpsk_phy_preamble_grt2  # grc-generated hier_block
import bladeRF
import time
import foo
import ieee802_15_4
import sip



class grt2_Dect_OQPSK(gr.top_block, Qt.QWidget):

    def __init__(self, Device='telos07_away', OutDir="/home/tmega/Tese/gr-ieee802-15-4_tmega/testSample/gr_dump/"):
        gr.top_block.__init__(self, "IEEE 802.15.4 Transceiver using OQPSK PHY, Preamble Isolation and DNA", catch_exceptions=True)
        Qt.QWidget.__init__(self)
        self.setWindowTitle("IEEE 802.15.4 Transceiver using OQPSK PHY, Preamble Isolation and DNA")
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

        self.settings = Qt.QSettings("GNU Radio", "grt2_Dect_OQPSK")

        try:
            geometry = self.settings.value("geometry")
            if geometry:
                self.restoreGeometry(geometry)
        except BaseException as exc:
            print(f"Qt GUI: Could not restore geometry: {str(exc)}", file=sys.stderr)

        ##################################################
        # Parameters
        ##################################################
        self.Device = Device
        self.OutDir = OutDir

        ##################################################
        # Variables
        ##################################################
        self.samp_rate = samp_rate = 4000000
        self.tx_gain = tx_gain = 0.75
        self.samples_Device = samples_Device = OutDir + Device + "_CH20"
        self.rx_gain = rx_gain = 0.75
        self.preamble_len = preamble_len = int(samp_rate*0.5e-6*320)
        self.peaks_Device = peaks_Device = OutDir + Device + "_CH20_peaks.bin"
        self.freq = freq = 2450000000
        self.fc_tx = fc_tx = 2.405e9
        self.fc_rx = fc_rx = 2.405e9
        self.dna_Device = dna_Device = OutDir + Device + "_CH20_rfdna.bin"
        self.cfo_Device = cfo_Device = OutDir + Device + "_CH20_cfo.bin"
        self.bandwidth_chooser = bandwidth_chooser = samp_rate
        self.bandwidth = bandwidth = samp_rate/2
        self.Input_file = Input_file = "/mnt/hgfs/Dados_Isabel/Raw/" + Device + "/samples.cap"

        ##################################################
        # Blocks
        ##################################################

        # Create the options list
        self._freq_options = [2405000000, 2410000000, 2415000000, 2420000000, 2425000000, 2430000000, 2435000000, 2440000000, 2445000000, 2450000000, 2455000000, 2460000000, 2465000000, 2470000000, 2475000000, 2480000000]
        # Create the labels list
        self._freq_labels = ['11', '12', '13', '14', '15', '16', '17', '18', '19', '20', '21', '22', '23', '24', '25', '26']
        # Create the combo box
        self._freq_tool_bar = Qt.QToolBar(self)
        self._freq_tool_bar.addWidget(Qt.QLabel("Channel" + ": "))
        self._freq_combo_box = Qt.QComboBox()
        self._freq_tool_bar.addWidget(self._freq_combo_box)
        for _label in self._freq_labels: self._freq_combo_box.addItem(_label)
        self._freq_callback = lambda i: Qt.QMetaObject.invokeMethod(self._freq_combo_box, "setCurrentIndex", Qt.Q_ARG("int", self._freq_options.index(i)))
        self._freq_callback(self.freq)
        self._freq_combo_box.currentIndexChanged.connect(
            lambda i: self.set_freq(self._freq_options[i]))
        # Create the radio buttons
        self.top_layout.addWidget(self._freq_tool_bar)
        self._tx_gain_range = qtgui.Range(0, 1, 0.01, 0.75, 200)
        self._tx_gain_win = qtgui.RangeWidget(self._tx_gain_range, self.set_tx_gain, "'tx_gain'", "counter_slider", float, QtCore.Qt.Horizontal)
        self.top_layout.addWidget(self._tx_gain_win)
        self._rx_gain_range = qtgui.Range(0, 1, 0.01, 0.75, 200)
        self._rx_gain_win = qtgui.RangeWidget(self._rx_gain_range, self.set_rx_gain, "'rx_gain'", "counter_slider", float, QtCore.Qt.Horizontal)
        self.top_layout.addWidget(self._rx_gain_win)
        self.qtgui_time_sink_x_4 = qtgui.time_sink_c(
            (preamble_len*2), #size
            samp_rate, #samp_rate
            "Detected IEEE 802.154 SHR & USRP Passthrough", #name
            2, #number of inputs
            None # parent
        )
        self.qtgui_time_sink_x_4.set_update_time(0.10)
        self.qtgui_time_sink_x_4.set_y_axis(-1, 1)

        self.qtgui_time_sink_x_4.set_y_label('Amplitude', "Normalized Amplitude")

        self.qtgui_time_sink_x_4.enable_tags(True)
        self.qtgui_time_sink_x_4.set_trigger_mode(qtgui.TRIG_MODE_FREE, qtgui.TRIG_SLOPE_POS, 0.0, 0, 0, "")
        self.qtgui_time_sink_x_4.enable_autoscale(False)
        self.qtgui_time_sink_x_4.enable_grid(False)
        self.qtgui_time_sink_x_4.enable_axis_labels(True)
        self.qtgui_time_sink_x_4.enable_control_panel(False)
        self.qtgui_time_sink_x_4.enable_stem_plot(False)


        labels = ['USRP Re', 'USRP Im', 'SHR Re', 'SHR Im', 'Signal 5',
            'Signal 6', 'Signal 7', 'Signal 8', 'Signal 9', 'Signal 10']
        widths = [1, 1, 1, 1, 1,
            1, 1, 1, 1, 1]
        colors = ['blue', 'red', 'green', 'black', 'cyan',
            'magenta', 'yellow', 'dark red', 'dark green', 'dark blue']
        alphas = [1.0, 1.0, 1.0, 1.0, 1.0,
            1.0, 1.0, 1.0, 1.0, 1.0]
        styles = [1, 1, 1, 1, 1,
            1, 1, 1, 1, 1]
        markers = [-1, -1, -1, -1, -1,
            -1, -1, -1, -1, -1]


        for i in range(4):
            if len(labels[i]) == 0:
                if (i % 2 == 0):
                    self.qtgui_time_sink_x_4.set_line_label(i, "Re{{Data {0}}}".format(i/2))
                else:
                    self.qtgui_time_sink_x_4.set_line_label(i, "Im{{Data {0}}}".format(i/2))
            else:
                self.qtgui_time_sink_x_4.set_line_label(i, labels[i])
            self.qtgui_time_sink_x_4.set_line_width(i, widths[i])
            self.qtgui_time_sink_x_4.set_line_color(i, colors[i])
            self.qtgui_time_sink_x_4.set_line_style(i, styles[i])
            self.qtgui_time_sink_x_4.set_line_marker(i, markers[i])
            self.qtgui_time_sink_x_4.set_line_alpha(i, alphas[i])

        self._qtgui_time_sink_x_4_win = sip.wrapinstance(self.qtgui_time_sink_x_4.qwidget(), Qt.QWidget)
        self.top_layout.addWidget(self._qtgui_time_sink_x_4_win)
        self.ieee802_15_4_oqpsk_phy_preamble_grt2_0 = ieee802_15_4_oqpsk_phy_preamble_grt2(
            buffer_len=4,
            burst_trigger=0.3,
            output_file=samples_Device,
            samp_rate=samp_rate,
            samples_after_packet=256,
            samples_before_packet=448,
            threshold=10,
        )
        self.ieee802_15_4_mac_0_0 = ieee802_15_4.mac(False,0x8841,0,0x0022,0xffff,0x0002)
        self.foo_wireshark_connector_0_0 = foo.wireshark_connector(195, False)
        self.blocks_null_sink_3 = blocks.null_sink(gr.sizeof_float*1)
        self.blocks_null_sink_2_0 = blocks.null_sink(gr.sizeof_gr_complex*1)
        self.blocks_null_sink_1_0 = blocks.null_sink(gr.sizeof_float*1)
        self.blocks_null_sink_1 = blocks.null_sink(gr.sizeof_int*1)
        self.blocks_message_strobe_0_0 = blocks.message_strobe(pmt.cons(pmt.PMT_NIL, pmt.init_u8vector(30, [0x3f, 0x63] + [0]*28)), 1000)
        self.blocks_file_sink_0_0 = blocks.file_sink(gr.sizeof_char*1, OutDir + Device + "_CH20.pcap", False)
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
        self.bladeRF_source_0.set_gain(1, 0)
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
        self.bladeRF_sink_0.set_center_freq(2.45e9,0)
        self.bladeRF_sink_0.set_bandwidth(2e6,0)
        self.bladeRF_sink_0.set_gain(1, 0)
        self.bladeRF_sink_0.set_if_gain(20, 0)
        self._bandwidth_chooser_range = qtgui.Range(samp_rate, samp_rate*10, 1e6, samp_rate, 200)
        self._bandwidth_chooser_win = qtgui.RangeWidget(self._bandwidth_chooser_range, self.set_bandwidth_chooser, "'bandwidth_chooser'", "counter_slider", float, QtCore.Qt.Horizontal)
        self.top_layout.addWidget(self._bandwidth_chooser_win)


        ##################################################
        # Connections
        ##################################################
        self.msg_connect((self.blocks_message_strobe_0_0, 'strobe'), (self.ieee802_15_4_mac_0_0, 'app in'))
        self.msg_connect((self.ieee802_15_4_mac_0_0, 'app out'), (self.ieee802_15_4_oqpsk_phy_preamble_grt2_0, 'txin'))
        self.msg_connect((self.ieee802_15_4_oqpsk_phy_preamble_grt2_0, 'rxout'), (self.foo_wireshark_connector_0_0, 'in'))
        self.connect((self.bladeRF_source_0, 0), (self.ieee802_15_4_oqpsk_phy_preamble_grt2_0, 0))
        self.connect((self.foo_wireshark_connector_0_0, 0), (self.blocks_file_sink_0_0, 0))
        self.connect((self.ieee802_15_4_oqpsk_phy_preamble_grt2_0, 0), (self.bladeRF_sink_0, 0))
        self.connect((self.ieee802_15_4_oqpsk_phy_preamble_grt2_0, 5), (self.blocks_null_sink_1, 0))
        self.connect((self.ieee802_15_4_oqpsk_phy_preamble_grt2_0, 1), (self.blocks_null_sink_1_0, 0))
        self.connect((self.ieee802_15_4_oqpsk_phy_preamble_grt2_0, 2), (self.blocks_null_sink_2_0, 0))
        self.connect((self.ieee802_15_4_oqpsk_phy_preamble_grt2_0, 4), (self.blocks_null_sink_3, 0))
        self.connect((self.ieee802_15_4_oqpsk_phy_preamble_grt2_0, 3), (self.qtgui_time_sink_x_4, 1))
        self.connect((self.ieee802_15_4_oqpsk_phy_preamble_grt2_0, 2), (self.qtgui_time_sink_x_4, 0))


    def closeEvent(self, event):
        self.settings = Qt.QSettings("GNU Radio", "grt2_Dect_OQPSK")
        self.settings.setValue("geometry", self.saveGeometry())
        self.stop()
        self.wait()

        event.accept()

    def get_Device(self):
        return self.Device

    def set_Device(self, Device):
        self.Device = Device
        self.set_Input_file("/mnt/hgfs/Dados_Isabel/Raw/" + self.Device + "/samples.cap")
        self.set_cfo_Device(self.OutDir + self.Device + "_CH20_cfo.bin")
        self.set_dna_Device(self.OutDir + self.Device + "_CH20_rfdna.bin")
        self.set_peaks_Device(self.OutDir + self.Device + "_CH20_peaks.bin")
        self.set_samples_Device(self.OutDir + self.Device + "_CH20")
        self.blocks_file_sink_0_0.open(self.OutDir + self.Device + "_CH20.pcap")

    def get_OutDir(self):
        return self.OutDir

    def set_OutDir(self, OutDir):
        self.OutDir = OutDir
        self.set_cfo_Device(self.OutDir + self.Device + "_CH20_cfo.bin")
        self.set_dna_Device(self.OutDir + self.Device + "_CH20_rfdna.bin")
        self.set_peaks_Device(self.OutDir + self.Device + "_CH20_peaks.bin")
        self.set_samples_Device(self.OutDir + self.Device + "_CH20")
        self.blocks_file_sink_0_0.open(self.OutDir + self.Device + "_CH20.pcap")

    def get_samp_rate(self):
        return self.samp_rate

    def set_samp_rate(self, samp_rate):
        self.samp_rate = samp_rate
        self.set_bandwidth(self.samp_rate/2)
        self.set_bandwidth_chooser(self.samp_rate)
        self.set_preamble_len(int(self.samp_rate*0.5e-6*320))
        self.bladeRF_sink_0.set_sample_rate(self.samp_rate)
        self.bladeRF_source_0.set_sample_rate(self.samp_rate)
        self.ieee802_15_4_oqpsk_phy_preamble_grt2_0.set_samp_rate(self.samp_rate)
        self.qtgui_time_sink_x_4.set_samp_rate(self.samp_rate)

    def get_tx_gain(self):
        return self.tx_gain

    def set_tx_gain(self, tx_gain):
        self.tx_gain = tx_gain

    def get_samples_Device(self):
        return self.samples_Device

    def set_samples_Device(self, samples_Device):
        self.samples_Device = samples_Device
        self.ieee802_15_4_oqpsk_phy_preamble_grt2_0.set_output_file(self.samples_Device)

    def get_rx_gain(self):
        return self.rx_gain

    def set_rx_gain(self, rx_gain):
        self.rx_gain = rx_gain

    def get_preamble_len(self):
        return self.preamble_len

    def set_preamble_len(self, preamble_len):
        self.preamble_len = preamble_len

    def get_peaks_Device(self):
        return self.peaks_Device

    def set_peaks_Device(self, peaks_Device):
        self.peaks_Device = peaks_Device

    def get_freq(self):
        return self.freq

    def set_freq(self, freq):
        self.freq = freq
        self._freq_callback(self.freq)
        self.bladeRF_source_0.set_center_freq(self.freq, 0)

    def get_fc_tx(self):
        return self.fc_tx

    def set_fc_tx(self, fc_tx):
        self.fc_tx = fc_tx

    def get_fc_rx(self):
        return self.fc_rx

    def set_fc_rx(self, fc_rx):
        self.fc_rx = fc_rx

    def get_dna_Device(self):
        return self.dna_Device

    def set_dna_Device(self, dna_Device):
        self.dna_Device = dna_Device

    def get_cfo_Device(self):
        return self.cfo_Device

    def set_cfo_Device(self, cfo_Device):
        self.cfo_Device = cfo_Device

    def get_bandwidth_chooser(self):
        return self.bandwidth_chooser

    def set_bandwidth_chooser(self, bandwidth_chooser):
        self.bandwidth_chooser = bandwidth_chooser

    def get_bandwidth(self):
        return self.bandwidth

    def set_bandwidth(self, bandwidth):
        self.bandwidth = bandwidth

    def get_Input_file(self):
        return self.Input_file

    def set_Input_file(self, Input_file):
        self.Input_file = Input_file



def argument_parser():
    parser = ArgumentParser()
    parser.add_argument(
        "--Device", dest="Device", type=str, default='telos07_away',
        help="Set telos07_away [default=%(default)r]")
    return parser


def main(top_block_cls=grt2_Dect_OQPSK, options=None):
    if options is None:
        options = argument_parser().parse_args()
    if gr.enable_realtime_scheduling() != gr.RT_OK:
        gr.logger("realtime").warn("Error: failed to enable real-time scheduling.")

    qapp = Qt.QApplication(sys.argv)

    tb = top_block_cls(Device=options.Device)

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
