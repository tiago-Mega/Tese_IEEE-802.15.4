/* -*- c++ -*- */
/*
 * Copyright 2023 GNU Radio;Bernardo,Luis.
 *
 * SPDX-License-Identifier: GPL-3.0-or-later
 */

#ifndef INCLUDED_IEEE802_15_4_NOVA_CLOCK_RECOVERY_PP_FF_H
#define INCLUDED_IEEE802_15_4_NOVA_CLOCK_RECOVERY_PP_FF_H

#include <gnuradio/block.h>
#include <gnuradio/ieee802_15_4_Nova/api.h>

namespace gr {
namespace ieee802_15_4_Nova {

/*!
   * \brief Mueller and Müller (M&M) based clock recovery block with float input, float
   * output. \ingroup synchronizers_blk
   *
   * \details
   * This implements the Mueller and Müller (M&M) discrete-time
   * error-tracking synchronizer.
   *
   * The peak to peak input signal amplitude must be symmetrical
   * about zero, as the M&M timing error detector (TED) is a
   * decision directed TED, and this block uses a symbol decision
   * slicer referenced at zero.
   *
   * The input signal peak amplitude should be controlled to a
   * consistent level (e.g. +/- 1.0) before this block to achieve
   * consistent results for given gain settings; as the TED's output
   * error signal is directly affected by the input amplitude.
   *
   * The input signal must have peaks in order for the TED to output
   * a correct error signal. If the input signal pulses do not have
   * peaks (e.g. rectangular pulses) the input signal should be
   * conditioned with a matched pulse filter or other appropriate
   * filter to peak the input pulses. For a rectangular base pulse
   * that is N samples wide, the matched filter taps would be
   * [1.0/float(N)]*N, or in other words a moving average over N
   * samples.
   *
   * This block will output samples at a rate of one sample per
   * recovered symbol, and is thus not outputting at a constant rate.
   *
   * Output symbols are not a subset of input, but may be interpolated.
   *
   * See "Digital Communication Receivers: Synchronization, Channel
   * Estimation and Signal Processing" by Heinrich Meyr, Marc
   * Moeneclaey, & Stefan Fechtel.  ISBN 0-471-50275-8.
   */
class IEEE802_15_4_NOVA_API clock_recovery_pp_ff : virtual public gr::block
{
public:
    typedef std::shared_ptr<clock_recovery_pp_ff> sptr;

    /*!
     * Make a M&M clock recovery block.
     *
     * \param omega Initial estimate of samples per symbol
     * \param gain_omega Gain setting for omega update loop
     * \param mu Initial estimate of phase of sample
     * \param gain_mu Gain setting for mu update loop
     * \param omega_relative_limit maximum relative deviation from omega
	 *
     * \brief Return a shared_ptr to a new instance of
     * ieee802_15_4::ieee802_15_4_clock_recovery_pp.
     *
     * To avoid accidental use of raw pointers,
     * ieee802_15_4::ieee802_15_4_clock_recovery_pp's constructor is in a private
     * implementation class. ieee802_15_4::ieee802_15_4_clock_recovery_pp::make is the
     * public interface for creating new instances.
     */
    static sptr make(float omega = 2,
                     float gain_omega = 0.000225,
                     float mu = 0.5,
                     float gain_mu = 0.03,
                     float omega_relative_limit = 0.0002);

    virtual void set_verbose(bool verbose) = 0;
    virtual void set_gain_mu(float gain_mu) = 0;
    virtual void set_gain_omega(float gain_omega) = 0;
    virtual void set_mu(float mu) = 0;
    virtual void set_omega(float omega) = 0;
    virtual void set_omega_relative_limit(float omega_relative_limit) = 0;

    virtual bool get_verbose() const = 0;
    virtual float get_gain_mu() const = 0;
    virtual float get_gain_omega() const = 0;
    virtual float get_mu() const = 0;
    virtual float get_omega() const = 0;
    virtual float get_omega_relative_limit() const = 0;
};

} // namespace ieee802_15_4_Nova
} // namespace gr

#endif /* INCLUDED_IEEE802_15_4_NOVA_CLOCK_RECOVERY_PP_FF_H */
