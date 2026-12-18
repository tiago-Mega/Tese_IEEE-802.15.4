/* -*- c++ -*- */
/*
 * Copyright 2023 GNU Radio;Bernardo,Luis.
 *
 * SPDX-License-Identifier: GPL-3.0-or-later
 */

#include "clock_recovery_pp_ff_impl.h"
#include <gnuradio/io_signature.h>
#include <gnuradio/math.h>
#include <stdexcept>

namespace gr {
namespace ieee802_15_4_Nova {

clock_recovery_pp_ff::sptr clock_recovery_pp_ff::make(
    float omega, float gain_omega, float mu, float gain_mu, float omega_relative_limit)
{
    return gnuradio::make_block_sptr<clock_recovery_pp_ff_impl>(
        omega, gain_omega, mu, gain_mu, omega_relative_limit);
}


/*
 * The private constructor
 */
clock_recovery_pp_ff_impl::clock_recovery_pp_ff_impl(
    float omega, float gain_omega, float mu, float gain_mu, float omega_relative_limit)
    : gr::block("clock_recovery_pp_ff",
    		gr::io_signature::make(
    								1 /* min inputs */, 1 /* max inputs */, sizeof(float)),
    							gr::io_signature::make2(
    								2 /* min outputs */, 2 /*max outputs */, sizeof(float), sizeof(int))),
    				  d_mu(mu),
    				  d_gain_mu(gain_mu),
    				  d_gain_omega(gain_omega),
    				  d_omega_relative_limit(omega_relative_limit),
    				  d_last_sample(0),
    				  d_interp(new filter::mmse_fir_interpolator_ff()) {

    if (omega < 1)
        throw std::out_of_range("clock rate must be > 0");
    if (gain_mu < 0 || gain_omega < 0)
        throw std::out_of_range("Gains must be non-negative");

    set_omega(omega); // also sets min and max omega
    set_inverse_relative_rate(omega);
    enable_update_rate(true); // fixes tag propagation through variable rate block

}

/*
 * Our virtual destructor.
 */
clock_recovery_pp_ff_impl::~clock_recovery_pp_ff_impl() {
	delete d_interp;
}

void clock_recovery_pp_ff_impl::forecast(int noutput_items,
                                         gr_vector_int& ninput_items_required)
{
    unsigned ninputs = ninput_items_required.size();
    for (unsigned i = 0; i < ninputs; i++)
        ninput_items_required[i] =
            (int)ceil((noutput_items * d_omega) + d_interp->ntaps());
}

static inline float slice(float x) { return x < 0 ? -1.0F : 1.0F; }

void clock_recovery_pp_ff_impl::set_omega(float omega)
{
    d_omega = omega;
    d_omega_mid = omega;
    d_omega_lim = d_omega_mid * d_omega_relative_limit;
}


int clock_recovery_pp_ff_impl::general_work(int noutput_items,
                                            gr_vector_int& ninput_items,
                                            gr_vector_const_void_star& input_items,
                                            gr_vector_void_star& output_items)
{
	const float* in = (const float*)input_items[0];
	assert(output_items.size() >= 2);
	float* out = (float*)output_items[0];
	int* out_sync = (int*)output_items[1];	// incremental jumps in the sequence

    int ii = 0;                                   // input index
    int oo = 0;                                   // output index
    int ni = ninput_items[0] - d_interp->ntaps(); // don't use more input than this
    float mm_val;

//	    fprintf(stderr, "clock_recovery_mm2_ff_impl:general_work()\n"), fflush(stderr);

    // Do <+signal processing+>
    while (oo < noutput_items && ii < ni) {
        // produce output sample
        out[oo] = d_interp->interpolate(&in[ii], d_mu);
        mm_val = slice(d_last_sample) * out[oo] - slice(out[oo]) * d_last_sample;
        d_last_sample = out[oo];

        d_omega = d_omega + d_gain_omega * mm_val;
        d_omega = d_omega_mid + gr::branchless_clip(d_omega - d_omega_mid, d_omega_lim);
        d_mu = d_mu + d_omega + d_gain_mu * mm_val;

        ii += (int)floor(d_mu);
        out_sync[oo]= (int)floor(d_mu);
        d_mu = d_mu - floor(d_mu);
        oo++;
    }

	// Tell runtime system how many input items we consumed on
	// each input stream.
	consume_each (ii);

	// Tell runtime system how many output items we produced.
	return oo;
/*
	auto in = static_cast<const input_type*>(input_items[0]);
    auto out = static_cast<output_type*>(output_items[0]);

# p r a g m a message("Implement the signal processing in your block and remove this warning")
    // Do <+signal processing+>
    // Tell runtime system how many input items we consumed on
    // each input stream.
    consume_each(noutput_items);

    // Tell runtime system how many output items we produced.
    return noutput_items;*/
}

} /* namespace ieee802_15_4_Nova */
} /* namespace gr */
