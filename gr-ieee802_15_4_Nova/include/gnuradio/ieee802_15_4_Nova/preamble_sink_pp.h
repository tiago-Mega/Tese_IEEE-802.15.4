/* -*- c++ -*- */
/*
 * Copyright 2023 Schmid,Thomas;Bloessl,Bastian;Cruz,Frankie;Bernardo,Luis.
 *
 * SPDX-License-Identifier: GPL-3.0-or-later
 */

#ifndef INCLUDED_IEEE802_15_4_NOVA_PREAMBLE_SINK_PP_H
#define INCLUDED_IEEE802_15_4_NOVA_PREAMBLE_SINK_PP_H

#include <gnuradio/block.h>
#include <gnuradio/ieee802_15_4_Nova/api.h>

namespace gr {
namespace ieee802_15_4_Nova {

/* !
 * SAVE enable/disable saving file statistics
 * or everything else.
 */
enum SAVE {
	NO = 0, YES = 1
};

/* !
 * CRC will be used to determine if either crc verified data will be output
 * or everything else.
 */
enum CRC {
	ALL_DATA = 0, CRC_ONLY = 1
};

/* !
 * DebugType will be used to determine the level of debugging outputs that will be enabled/disabled
 */
enum DebugType {
	ALL_OFF = 0,
	CHIP_ON = 1,
	PACKET_ON = 2,
	USRP_ON = 4,
	CHIP_PACKET_ON = 3,
	CHIP_USRP_ON = 5,
	PACKET_USRP_ON = 6,
	ALL_ON = 7
};


/*!
 * \brief <+description of block+>
 * \ingroup ieee802_15_4_Nova
 *
 */
class IEEE802_15_4_NOVA_API preamble_sink_pp : virtual public gr::block
{
public:
    typedef std::shared_ptr<preamble_sink_pp> sptr;

    /*!
     * \brief Return a shared_ptr to a new instance of
     * ieee802_15_4_Nova::preamble_sink_pp.
     *
     * To avoid accidental use of raw pointers, ieee802_15_4_Nova::preamble_sink_pp's
     * constructor is in a private implementation
     * class. ieee802_15_4_Nova::preamble_sink_pp::make is the public interface for
     * creating new instances.
     */
    static sptr make(float samp_rate,
                     unsigned int threshold,
                     unsigned int buffer,
                     float burst_trigger,
                     DebugType debug,
                     CRC crc,
                     SAVE save_stats_switch,
                     std::string save_stats_file,
                     SAVE save_packet_switch,
                     int samples_after_packet,
                     int samples_before_packet,
                     SAVE save_preamble_switch);

	virtual void set_threshold(const unsigned int &threshold) = 0;
	virtual void set_samp_rate(const float &samp_rate) = 0;
	virtual void set_buffer_size(const unsigned int &buffer_size) = 0;
	virtual void set_burst_trigger(const float &burst_trigger) = 0;
	virtual void set_debug(const DebugType &debug) = 0;
	virtual void set_crc(const CRC &crc) = 0;
	virtual void set_save_stats_switch(const SAVE &save_stats_switch) = 0;
	virtual void set_save_stats_file(const std::string &save_stats_file) = 0;
	virtual void set_save_packet_switch(const SAVE &save_packet_switch) = 0;
	virtual void set_samples_after_packet(const int samples_after_packet) = 0;
	virtual void set_samples_before_packet(const int samples_before_packet) = 0;
	virtual void set_save_preamble_switch(const SAVE &save_packet_switch) = 0;

	virtual unsigned int get_threshold() const = 0;
	virtual float get_samp_rate() const = 0;
	virtual unsigned int get_buffer_size() const = 0;
	virtual float get_burst_trigger() const = 0;
	virtual DebugType get_debug() const = 0;
	virtual SAVE get_save_stats_switch() const = 0;
	virtual std::string get_save_stats_file() const = 0;
	virtual SAVE get_save_packet_switch() const = 0;
	virtual int get_samples_after_packet() const = 0;
	virtual int get_samples_before_packet() const = 0;
	virtual SAVE get_save_preamble_switch() const = 0;
};

} // namespace ieee802_15_4_Nova
} // namespace gr

#endif /* INCLUDED_IEEE802_15_4_NOVA_PREAMBLE_SINK_PP_H */
