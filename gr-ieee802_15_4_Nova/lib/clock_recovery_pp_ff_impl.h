/* -*- c++ -*- */
/*
 * Copyright 2023 GNU Radio;Bernardo,Luis.
 *
 * SPDX-License-Identifier: GPL-3.0-or-later
 */

#ifndef INCLUDED_IEEE802_15_4_NOVA_CLOCK_RECOVERY_PP_FF_IMPL_H
#define INCLUDED_IEEE802_15_4_NOVA_CLOCK_RECOVERY_PP_FF_IMPL_H

#include <gnuradio/ieee802_15_4_Nova/clock_recovery_pp_ff.h>
#include <gnuradio/filter/mmse_fir_interpolator_ff.h>

namespace gr {
namespace ieee802_15_4_Nova {

class clock_recovery_pp_ff_impl : public clock_recovery_pp_ff
{
private:
   float d_mu;                   // fractional sample position [0.0, 1.0]
   float d_gain_mu;              // gain for adjusting mu
   float d_omega;                // nominal frequency
   float d_gain_omega;           // gain for adjusting omega
   float d_omega_relative_limit; // used to compute min and max omega
   float d_omega_mid;            // average omega
   float d_omega_lim;            // actual omega clipping limit

   float d_last_sample;
   filter::mmse_fir_interpolator_ff* d_interp;

   bool d_verbose;

public:
    clock_recovery_pp_ff_impl(float omega,
                              float gain_omega,
                              float mu,
                              float gain_mu,
                              float omega_relative_limit);
    ~clock_recovery_pp_ff_impl();

    // Where all the action really happens
    void forecast(int noutput_items, gr_vector_int& ninput_items_required);

    int general_work(int noutput_items,
                     gr_vector_int& ninput_items,
                     gr_vector_const_void_star& input_items,
                     gr_vector_void_star& output_items);

    void set_verbose(bool verbose) { d_verbose = verbose; }
    void set_gain_mu(float gain_mu) { d_gain_mu = gain_mu; }
    void set_gain_omega(float gain_omega) { d_gain_omega = gain_omega; }
    void set_mu(float mu) { d_mu = mu; }
    void set_omega_relative_limit(float omega_relative_limit)
    	  	  	  	  	  { d_omega_relative_limit = omega_relative_limit; }
    void set_omega(float omega);

    virtual bool get_verbose() const { return d_verbose; }
    virtual float get_gain_mu() const { return d_gain_mu; }
    virtual float get_gain_omega() const { return d_gain_omega; }
    virtual float get_mu() const { return d_mu; }
    virtual float get_omega_relative_limit() const { return d_omega_relative_limit; }
    virtual float get_omega() const { return d_omega; }

};

} // namespace ieee802_15_4_Nova
} // namespace gr

#endif /* INCLUDED_IEEE802_15_4_NOVA_CLOCK_RECOVERY_PP_FF_IMPL_H */
