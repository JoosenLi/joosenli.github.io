---
permalink: /
title: ""
excerpt: ""
author_profile: true
redirect_from: 
  - /about/
  - /about.html
---

<span class='anchor' id='about-me'></span>

👋I am a **PhD student  in the [MIND Team](https://mind.gitlabpages.inria.fr/team_page/) at CEA / Inria**, based in Paris, and enrolled at **Université Paris-Saclay**. My PhD is supervised by **Dr. Philippe Ciuciu** and **Dr. Chaithya G. R.**, focusing on advanced methods for **functional brain MRI**.

My research centers on **deep learning for accelerated whole-brain, high-resolution functional MRI reconstruction**, with a particular emphasis on combining self-supervised learning and transfer learning with physical modeling of MRI reconstruction. My main research interests include:


- **Continuous, analytical representations** for MRI reconstruction and simulation

<div class="explainer">
<button class="explainer__open" type="button" aria-haspopup="dialog">
  <span class="explainer__thumb explainer__thumb--split" aria-hidden="true"><img src="/images/approach/smooth.webp" width="280" height="280" alt="" loading="lazy" decoding="async"><img src="/images/approach/voxel.webp" width="280" height="280" alt="" loading="lazy" decoding="async"></span>
  <span class="explainer__text"><b>From voxels to continuous images</b>Instead of a grid of voxels, an image can be described as one continuous object, linked directly to what the scanner measures.<span class="explainer__more">Click to explore <i aria-hidden="true">→</i></span></span>
</button>
<dialog class="explainer__dialog explainer__dialog--tabs" aria-labelledby="approach-title">
<button class="explainer__close" type="button" aria-label="Close">×</button>
<figure class="approach">
  <p class="approach__title" id="approach-title">From voxels to continuous images</p>
  <p class="approach__lead">MRI reconstruction algorithms usually divide the image into a grid of voxels. Instead, the image can be described as one continuous object, linked directly to what the scanner measures.</p>
  <div class="approach__tabs" role="tablist" aria-label="Two directions" hidden>
    <button type="button" role="tab" id="approach-tab-1" aria-controls="approach-panel-1" aria-selected="true">Reconstruction<small>from signal to image</small></button>
    <button type="button" role="tab" id="approach-tab-2" aria-controls="approach-panel-2" aria-selected="false" tabindex="-1">Simulation<small>from image to signal</small></button>
  </div>
  <div class="approach__panels">
    <div class="approach__panel is-active" id="approach-panel-1" role="tabpanel" aria-labelledby="approach-tab-1">
      <div class="approach__row approach__row--loop">
        <div class="approach__text"><b>Optimize the voxel values</b><p>The image is a grid of voxels, adjusted until its prediction matches the scanner signal.</p></div>
        <div class="approach__loop"><div class="approach__flow"><span class="approach__tile"><img src="/images/approach/voxel.webp" width="280" height="280" alt="An image made of voxels" loading="lazy" decoding="async"><small>blocky image</small></span><span class="approach__track approach__track--square" aria-hidden="true"><i></i><i></i><i></i></span><span class="approach__tile approach__tile--prediction"><img src="/images/approach/signal.webp" width="280" height="280" alt="The signal predicted from the image" loading="lazy" decoding="async"><small>prediction</small></span><span class="approach__compare"><small>compare</small></span><span class="approach__tile approach__tile--signal"><img src="/images/approach/signal.webp" width="280" height="280" alt="The signal measured by the scanner" loading="lazy" decoding="async"><small>scanner signal</small></span></div><span class="approach__back"><small>update the voxels</small><i aria-hidden="true"></i></span></div>
      </div>
      <div class="approach__row approach__row--loop">
        <div class="approach__text"><b>Optimize continuous parameters, through a grid</b><p>A neural field or Gaussians describe a continuous image, still sampled on a voxel grid to predict the signal.</p></div>
        <div class="approach__loop"><div class="approach__flow"><span class="approach__tile"><img src="/images/approach/parameters.webp" width="280" height="280" alt="A neural field or a set of Gaussians" loading="lazy" decoding="async"><small>continuous parameters</small></span><span class="approach__track approach__track--image" aria-hidden="true"><i></i><i></i><i></i></span><span class="approach__tile"><img src="/images/approach/smooth.webp" width="280" height="280" alt="A continuous image" loading="lazy" decoding="async"><small>continuous image</small></span><span class="approach__track approach__track--image" aria-hidden="true"><i></i><i></i><i></i></span><span class="approach__tile approach__tile--grid"><img src="/images/approach/voxel.webp" width="280" height="280" alt="The image sampled on a voxel grid" loading="lazy" decoding="async"><small>blocky image</small></span><span class="approach__track approach__track--square" aria-hidden="true"><i></i><i></i><i></i></span><span class="approach__tile approach__tile--prediction"><img src="/images/approach/signal.webp" width="280" height="280" alt="The signal predicted from the image" loading="lazy" decoding="async"><small>prediction</small></span><span class="approach__compare"><small>compare</small></span><span class="approach__tile approach__tile--signal"><img src="/images/approach/signal.webp" width="280" height="280" alt="The signal measured by the scanner" loading="lazy" decoding="async"><small>scanner signal</small></span></div><span class="approach__back"><small>update the parameters</small><i aria-hidden="true"></i></span></div>
      </div>
      <div class="approach__row approach__row--loop approach__row--ours">
        <div class="approach__text"><span class="approach__badge">Our approach</span> <b>Optimize continuous parameters, directly in k-space</b><p>The same parameters describe the image and its k-space, the domain the scanner measures. No grid in between.</p></div>
        <div class="approach__loop"><div class="approach__flow"><span class="approach__dual"><span class="approach__views"><span class="approach__tile"><img src="/images/approach/gaussians.webp" width="280" height="280" alt="The continuous image" loading="lazy" decoding="async"><small>image</small></span><span class="approach__equals" aria-hidden="true">⇄</span><span class="approach__tile approach__tile--signal"><img src="/images/approach/kspace.webp" width="280" height="280" alt="The same parameters seen in k-space" loading="lazy" decoding="async"><small>k-space</small></span></span><small>continuous parameters</small></span><span class="approach__compare approach__compare--long"><small>compare directly</small></span><span class="approach__tile approach__tile--signal"><img src="/images/approach/signal.webp" width="280" height="280" alt="The signal measured by the scanner" loading="lazy" decoding="async"><small>scanner signal</small></span></div><span class="approach__back approach__back--direct"><small>update the parameters</small><i aria-hidden="true"></i></span></div>
      </div>
      <p class="approach__goal"><strong>The goal:</strong> accurate images from faster scans.</p>
    </div>
    <div class="approach__panel" id="approach-panel-2" role="tabpanel" aria-labelledby="approach-tab-2">
      <div class="approach__row approach__row--loop approach__row--problem">
        <div class="approach__text"><span class="approach__badge">The problem</span> <b>The “inverse crime”</b><p>Grid reconstruction cannot reveal the errors of grid simulation, <strong>so its quality is overestimated</strong>.</p></div>
        <ol>
          <li><b>Object.</b> A voxel grid only approximates the real, continuous object.</li>
          <li><b>k-space.</b> So the simulated signal already contains an error.</li>
          <li><b>Image.</b> On the same grid, that error stays hidden: the test looks perfect. A real scan does not.</li>
        </ol>
        <div class="approach__crime">
          <div class="approach__plot"><svg viewBox="0 0 220 74" aria-hidden="true"><path class="p-axis" d="M8 6V68M23.7 6V68M39.4 6V68M55.1 6V68M70.8 6V68M86.5 6V68M102.2 6V68M117.8 6V68M133.5 6V68M149.2 6V68M164.9 6V68M180.6 6V68M196.3 6V68M212 6V68"/><path class="p-shade" d="M93.5 56V14H113.9V56z"/><path class="p-object" d="M8 56H93.5V14H113.9V56H212"/><path class="p-grid" d="M8 56V56H23.7V56H39.4V56H55.1V56H70.8V56H86.5V32.9H102.2V24.5H117.8V56H133.5V56H149.2V56H164.9V56H180.6V56H196.3V56H212"/></svg><b>1. object</b></div>
          <div class="approach__plot"><svg viewBox="0 0 220 74" aria-hidden="true"><path class="p-axis" d="M8 6V68M23.7 6V68M39.4 6V68M55.1 6V68M70.8 6V68M86.5 6V68M102.2 6V68M117.8 6V68M133.5 6V68M149.2 6V68M164.9 6V68M180.6 6V68M196.3 6V68M212 6V68"/><path class="p-shade" d="M93.5 56V14H113.9V56z"/><path class="p-cut" d="M8 56V57.8H23.7V56zM23.7 56V54H39.4V56zM39.4 56V58.4H55.1V56zM55.1 56V52.8H70.8V56zM70.8 56V61.3H86.5V56zM117.8 56V60.4H133.5V56zM133.5 56V53.1H149.2V56zM149.2 56V58.3H164.9V56zM164.9 56V54.1H180.6V56zM180.6 56V57.8H196.3V56zM196.3 56V54.3H212V56z"/><path class="p-object" d="M8 57.8V57.8H23.7V54H39.4V58.4H55.1V52.8H70.8V61.3H86.5V30.2H102.2V21.1H117.8V60.4H133.5V53.1H149.2V58.3H164.9V54.1H180.6V57.8H196.3V54.3H212"/><path class="p-grid" d="M8 56V56H23.7V56H39.4V56H55.1V56H70.8V56H86.5V32.9H102.2V24.5H117.8V56H133.5V56H149.2V56H164.9V56H180.6V56H196.3V56H212"/><path class="p-lead p-lead--cut" d="M172 36L128.8 61.4M132.5 55.8L128.8 61.4L135.5 60.9"/></svg><b>3. image</b><em class="approach__label approach__label--hidden">grid test:<br>zero error</em><em class="approach__label approach__label--ringing">real scan:<br>up to 13%</em></div>
          <div class="approach__between"><span>scan <i>↓</i></span><span class="approach__legend"><i class="is-object"></i>real object <i class="is-grid"></i>voxel grid</span><span><i>↑</i> reconstruct</span></div>
          <div class="approach__plot approach__plot--wide"><svg viewBox="0 0 456 96" aria-hidden="true"><path class="p-band" d="M118 3H338V93H118z"/><path class="p-axis" d="M8 62H448"/><path class="p-gap" d="M118 40.2 123.5 38 129 35.8 134.5 33.6 140 31.5 145.5 29.4 151 27.4 156.5 25.4 162 23.6 167.5 21.9 173 20.2 178.5 18.7 184 17.4 189.5 16.1 195 15.1 200.5 14.1 206 13.4 211.5 12.8 217 12.3 222.5 12.1 228 12 233.5 12.1 239 12.3 244.5 12.8 250 13.4 255.5 14.1 261 15.1 266.5 16.1 272 17.4 277.5 18.7 283 20.2 288.5 21.9 294 23.6 299.5 25.4 305 27.4 310.5 29.4 316 31.5 321.5 33.6 327 35.8 332.5 38 338 40.2L338 59.6 332.5 56 327 52.4 321.5 48.8 316 45.2 310.5 41.7 305 38.4 299.5 35.1 294 32 288.5 29 283 26.2 277.5 23.7 272 21.3 266.5 19.2 261 17.3 255.5 15.7 250 14.4 244.5 13.4 239 12.6 233.5 12.2 228 12 222.5 12.2 217 12.6 211.5 13.4 206 14.4 200.5 15.7 195 17.3 189.5 19.2 184 21.3 178.5 23.7 173 26.2 167.5 29 162 32 156.5 35.1 151 38.4 145.5 41.7 140 45.2 134.5 48.8 129 52.4 123.5 56 118 59.6z"/><path class="p-cut" d="M8 62L8 71.9 13.5 71.4 19 70.7 24.5 69.9 30 68.9 35.5 67.9 41 66.7 46.5 65.4 52 63.9 57.5 62.4 63 60.7 68.5 59 74 57.1 79.5 55.2 85 53.2 90.5 51.1 96 49 101.5 46.8 107 44.6 112.5 42.4 118 40.2L118 62z"/><path class="p-object p-object--cut" d="M8 71.9 13.5 71.4 19 70.7 24.5 69.9 30 68.9 35.5 67.9 41 66.7 46.5 65.4 52 63.9 57.5 62.4 63 60.7 68.5 59 74 57.1 79.5 55.2 85 53.2 90.5 51.1 96 49 101.5 46.8 107 44.6 112.5 42.4 118 40.2"/><path class="p-cut" d="M338 62L338 40.2 343.5 42.4 349 44.6 354.5 46.8 360 49 365.5 51.1 371 53.2 376.5 55.2 382 57.1 387.5 59 393 60.7 398.5 62.4 404 63.9 409.5 65.4 415 66.7 420.5 67.9 426 68.9 431.5 69.9 437 70.7 442.5 71.4 448 71.9L448 62z"/><path class="p-object p-object--cut" d="M338 40.2 343.5 42.4 349 44.6 354.5 46.8 360 49 365.5 51.1 371 53.2 376.5 55.2 382 57.1 387.5 59 393 60.7 398.5 62.4 404 63.9 409.5 65.4 415 66.7 420.5 67.9 426 68.9 431.5 69.9 437 70.7 442.5 71.4 448 71.9"/><path class="p-object" d="M118 40.2 123.5 38 129 35.8 134.5 33.6 140 31.5 145.5 29.4 151 27.4 156.5 25.4 162 23.6 167.5 21.9 173 20.2 178.5 18.7 184 17.4 189.5 16.1 195 15.1 200.5 14.1 206 13.4 211.5 12.8 217 12.3 222.5 12.1 228 12 233.5 12.1 239 12.3 244.5 12.8 250 13.4 255.5 14.1 261 15.1 266.5 16.1 272 17.4 277.5 18.7 283 20.2 288.5 21.9 294 23.6 299.5 25.4 305 27.4 310.5 29.4 316 31.5 321.5 33.6 327 35.8 332.5 38 338 40.2"/><path class="p-grid" d="M118 59.6 123.5 56 129 52.4 134.5 48.8 140 45.2 145.5 41.7 151 38.4 156.5 35.1 162 32 167.5 29 173 26.2 178.5 23.7 184 21.3 189.5 19.2 195 17.3 200.5 15.7 206 14.4 211.5 13.4 217 12.6 222.5 12.2 228 12 233.5 12.2 239 12.6 244.5 13.4 250 14.4 255.5 15.7 261 17.3 266.5 19.2 272 21.3 277.5 23.7 283 26.2 288.5 29 294 32 299.5 35.1 305 38.4 310.5 41.7 316 45.2 321.5 48.8 327 52.4 332.5 56 338 59.6"/><path class="p-lead p-lead--gap" d="M180 46L146.6 35M153.2 34L146.6 35L151.4 39.7"/><path class="p-lead p-lead--gap" d="M276 46L309.4 35M304.6 39.7L309.4 35L302.8 34"/><path class="p-lead p-lead--cut" d="M404 22L360 55.5M363 49.5L360 55.5L366.6 54.2"/></svg><b>2. k-space</b><em class="approach__label approach__label--gap">discretization error</em><em class="approach__label approach__label--cut">cut off by the scan</em><em class="approach__label approach__label--band">measured band</em></div>
        </div>
      </div>
      <div class="approach__row approach__row--loop">
        <div class="approach__text"><b>Simulate on a voxel grid</b><p>Voxels cut the link to the continuous subject, <strong>so it cannot be benchmarked fairly</strong>.</p></div>
        <div class="approach__loop"><div class="approach__flow"><span class="approach__tile"><img src="/images/approach/smooth.webp" width="280" height="280" alt="The continuous subject" loading="lazy" decoding="async"><small>continuous subject</small></span><span class="approach__track approach__track--image approach__track--first approach__track--cut"><span class="approach__sent" aria-hidden="true"><i></i><i></i></span><svg viewBox="0 0 16 16" aria-hidden="true"><path d="M3 3l10 10M13 3L3 13"/></svg><small>cut</small></span><span class="approach__tile approach__tile--grid"><img src="/images/approach/voxel.webp" width="280" height="280" alt="The image sampled on a voxel grid" loading="lazy" decoding="async"><small>blocky image</small></span><span class="approach__track approach__track--square approach__track--image" aria-hidden="true"><i></i><i></i><i></i></span><span class="approach__scan"><b>scan, step by step on the grid, with new errors</b><span><span class="approach__knob approach__knob--sequence"><img src="/images/approach/sequence.webp" width="160" height="160" alt="" loading="lazy" decoding="async"><small>sequence</small></span><span class="approach__knob approach__knob--contrast"><img src="/images/approach/contrast.webp" width="160" height="160" alt="" loading="lazy" decoding="async"><small>contrast</small></span><span class="approach__knob approach__knob--coils approach__knob--error"><img src="/images/approach/coils-grid.webp" width="160" height="160" alt="" loading="lazy" decoding="async"><small>coils<em>rasterization error</em></small></span><span class="approach__knob approach__knob--motion approach__knob--error"><img src="/images/approach/motion-grid.webp" width="160" height="160" alt="" loading="lazy" decoding="async"><small>motion<em>interpolation error</em></small></span><span class="approach__knob approach__knob--trajectory approach__knob--error"><img src="/images/approach/trajectory-grid.webp" width="160" height="160" alt="" loading="lazy" decoding="async"><small>trajectory<em>gridding error</em></small></span></span></span><span class="approach__track approach__track--square" aria-hidden="true"><i></i><i></i><i></i></span><span class="approach__tile approach__tile--signal"><img src="/images/approach/ghost.webp" width="280" height="280" alt="A simulated signal with errors from the grid" loading="lazy" decoding="async"><small>signal with errors</small></span></div><span class="approach__back approach__back--forward approach__back--errors"><small><span class="is-wide">simulation and reconstruction only use this part</span><span class="is-narrow">all based on the voxels</span></small></span></div>
      </div>
      <div class="approach__row approach__row--loop approach__row--ours">
        <div class="approach__text"><span class="approach__badge">Our approach</span> <b>Simulate in closed form</b><p>Gaussians and polyhedra are not only continuous: one formula gives their signal, at any point of k‑space.</p></div>
        <div class="approach__loop"><div class="approach__flow"><span class="approach__dual approach__dual--choice"><span class="approach__views"><span class="approach__tile"><img src="/images/approach/gaussians.webp" width="280" height="280" alt="An object made of Gaussians" loading="lazy" decoding="async"><small>Gaussians</small></span><span class="approach__or">or</span><span class="approach__tile"><img src="/images/approach/polyhedra.webp" width="280" height="280" alt="An object made of polyhedra" loading="lazy" decoding="async"><small>polyhedra</small></span><span class="approach__equals" aria-hidden="true">⇄</span><span class="approach__tile approach__tile--signal"><img src="/images/approach/kspace.webp" width="280" height="280" alt="The same parameters seen in k-space" loading="lazy" decoding="async"><small>k-space</small></span></span><small>continuous parameters</small></span><span class="approach__track approach__track--image" aria-hidden="true"><i></i><i></i><i></i></span><span class="approach__scan"><b>scan, applied to the parameters</b><span><span class="approach__knob approach__knob--sequence"><img src="/images/approach/sequence.webp" width="160" height="160" alt="" loading="lazy" decoding="async"><small>sequence</small></span><span class="approach__knob approach__knob--contrast"><img src="/images/approach/contrast.webp" width="160" height="160" alt="" loading="lazy" decoding="async"><small>contrast</small></span><span class="approach__knob approach__knob--coils"><img src="/images/approach/coils.webp" width="160" height="160" alt="" loading="lazy" decoding="async"><small>coils</small></span><span class="approach__knob approach__knob--motion"><img src="/images/approach/motion.webp" width="160" height="160" alt="" loading="lazy" decoding="async"><small>motion</small></span><span class="approach__knob approach__knob--trajectory"><img src="/images/approach/trajectory.webp" width="160" height="160" alt="" loading="lazy" decoding="async"><small>trajectory</small></span></span></span><span class="approach__track" aria-hidden="true"><i></i><i></i><i></i></span><span class="approach__tile approach__tile--signal"><img src="/images/approach/signal.webp" width="280" height="280" alt="The simulated signal" loading="lazy" decoding="async"><small>clean signal</small></span></div><span class="approach__back approach__back--forward"><small>one closed-form formula</small><i aria-hidden="true"></i></span></div>
      </div>
      <p class="approach__goal"><strong>The goal:</strong> test data we can trust to judge new methods. <strong>The rule:</strong> never reconstruct with the model that made the data.</p>
    </div>
  </div>
</figure>
</dialog>
</div>

- **Joint optimization of non-Cartesian trajectories and physics-driven fMRI reconstruction**

<div class="explainer">
<button class="explainer__open" type="button" aria-haspopup="dialog">
  <span class="explainer__thumb explainer__thumb--steps" aria-hidden="true"><img src="/images/pipeline/scanner.webp" width="146" height="112" alt="" loading="lazy" decoding="async"><span class="explainer__focus"><img src="/images/pipeline/algorithm.webp" width="97" height="77" alt="" loading="lazy" decoding="async"></span><img src="/images/pipeline/activation.webp" width="99" height="86" alt="" loading="lazy" decoding="async"></span>
  <span class="explainer__text"><b>The location of fMRI reconstruction</b>From task to findings, everything we learn from fMRI passes through reconstruction.<span class="explainer__more">Click to explore <i aria-hidden="true">→</i></span></span>
</button>
<dialog class="explainer__dialog" aria-labelledby="pipeline-title">
<button class="explainer__close" type="button" aria-label="Close">×</button>
<figure class="pipeline">
  <p class="pipeline__title" id="pipeline-title">The location of fMRI reconstruction</p>
  <p class="pipeline__lead">Everything we learn from fMRI passes through it. Select a step to look inside.</p>
  <div class="pipeline__steps" role="tablist" aria-label="From task to downstream uses">
    <button type="button" role="tab" id="pipeline-tab-1" aria-controls="pipeline-panel-1" aria-selected="false" tabindex="-1" style="--c: var(--p1)"><span class="pipeline__icon"><img src="/images/pipeline/monitor.webp" width="89" height="79" alt="" loading="lazy" decoding="async"></span><span class="pipeline__name">Task / Stimuli</span><span class="pipeline__field">biology</span></button>
    <button type="button" role="tab" id="pipeline-tab-2" aria-controls="pipeline-panel-2" aria-selected="false" tabindex="-1" style="--c: var(--p2)"><span class="pipeline__icon"><img src="/images/pipeline/brain.webp" width="154" height="134" alt="" loading="lazy" decoding="async"></span><span class="pipeline__name">Brain &amp; BOLD</span><span class="pipeline__field">biology</span></button>
    <button type="button" role="tab" id="pipeline-tab-3" aria-controls="pipeline-panel-3" aria-selected="false" tabindex="-1" style="--c: var(--p3)"><span class="pipeline__icon"><img src="/images/pipeline/scanner.webp" width="146" height="112" alt="" loading="lazy" decoding="async"></span><span class="pipeline__name">Acquisition</span><span class="pipeline__field">physics</span></button>
    <button type="button" role="tab" id="pipeline-tab-4" aria-controls="pipeline-panel-4" aria-selected="true" style="--c: var(--p4)"><span class="pipeline__icon"><img src="/images/pipeline/algorithm.webp" width="97" height="77" alt="" loading="lazy" decoding="async"></span><span class="pipeline__name">Reconstruction</span><span class="pipeline__field">computation</span></button>
    <button type="button" role="tab" id="pipeline-tab-5" aria-controls="pipeline-panel-5" aria-selected="false" tabindex="-1" style="--c: var(--p5)"><span class="pipeline__icon"><img src="/images/pipeline/activation.webp" width="99" height="86" alt="" loading="lazy" decoding="async"></span><span class="pipeline__name">Downstream uses</span><span class="pipeline__field">inference / ML</span></button>
    <span class="pipeline__link" aria-hidden="true" style="left: 20%; --c: var(--p1)"><i style="animation-delay: 0.00s"></i></span>
    <span class="pipeline__link" aria-hidden="true" style="left: 40%; --c: var(--p2)"><i style="animation-delay: 0.95s"></i></span>
    <span class="pipeline__link" aria-hidden="true" style="left: 60%; --c: var(--p3)"><i style="animation-delay: 1.90s"></i></span>
    <span class="pipeline__link" aria-hidden="true" style="left: 80%; --c: var(--p4)"><i style="animation-delay: 2.85s"></i></span>
    <span class="pipeline__bottleneck" aria-hidden="true"><span>Information bottleneck</span></span>
  </div>
  <div class="pipeline__panels">
    <div class="pipeline__panel" id="pipeline-panel-1" role="tabpanel" aria-labelledby="pipeline-tab-1" style="--c: var(--p1)">
      <p class="pipeline__heading"><b>1. Task / Stimuli</b>: a block or event-related design engages the brain</p>
      <div class="pipeline__body"><div class="pipeline__item"><div class="pipeline__pictures"><img src="/images/pipeline/checkerboard.webp" width="74" height="55" alt="" loading="lazy" decoding="async"><img src="/images/pipeline/monitor.webp" width="89" height="79" alt="" loading="lazy" decoding="async"></div><b>Visual</b></div><div class="pipeline__item"><div class="pipeline__pictures"><img src="/images/pipeline/hand.webp" width="117" height="74" alt="" loading="lazy" decoding="async"></div><b>Motor</b></div><div class="pipeline__item"><div class="pipeline__pictures"><img src="/images/pipeline/rest.webp" width="96" height="79" alt="" loading="lazy" decoding="async"></div><b>Resting state</b></div></div>
    </div>
    <div class="pipeline__panel" id="pipeline-panel-2" role="tabpanel" aria-labelledby="pipeline-tab-2" style="--c: var(--p2)">
      <p class="pipeline__heading"><b>2. Brain &amp; BOLD signal</b>: active regions change the blood oxygen level</p>
      <div class="pipeline__body pipeline__body--column"><div class="pipeline__item pipeline__item--plot"><svg viewBox="0 0 156 70" aria-hidden="true"><path d="M2 62H152m-6 -4l6 4l-6 4" stroke="var(--p-line)"/><path class="pipeline__draw" pathLength="1" d="M8 62V28M18 62V18M24 62V44M40 62V50M52 62V22M56 62V22M68 62V52M82 62V42M96 62V46M100 62V16M112 62V38M126 62V50M138 62V44"/></svg><b>Neural activity</b></div><span class="pipeline__arrow" aria-hidden="true">→</span><div class="pipeline__item pipeline__item--plot"><svg viewBox="0 0 156 70" aria-hidden="true"><path d="M2 62H152m-6 -4l6 4l-6 4" stroke="var(--p-line)"/><path class="pipeline__draw" pathLength="1" d="M8 62C28 62 34 14 54 14C80 14 84 62 146 61"/></svg><b>Hemodynamic response (HRF)</b></div><span class="pipeline__arrow" aria-hidden="true">→</span><div class="pipeline__item pipeline__item--plot"><svg viewBox="0 0 156 70" aria-hidden="true"><path d="M2 62H152m-6 -4l6 4l-6 4" stroke="var(--p-line)"/><path class="pipeline__draw" pathLength="1" d="M5.0 34.2L7.5 37.9L9.9 35.7L12.4 38.9L14.8 44.5L17.2 45.9L19.7 53.3L22.2 45.2L24.6 44.6L27.1 39.9L29.5 35.8L32.0 36.1L34.4 38.2L36.9 40.5L39.3 42.4L41.8 52.9L44.2 52.5L46.7 38.4L49.1 37.7L51.6 32.4L54.0 28.8L56.5 35.9L58.9 32.4L61.4 20.2L63.8 23.7L66.2 22.8L68.7 17.3L71.2 14.7L73.6 14.6L76.1 18.0L78.5 18.4L81.0 21.7L83.4 34.1L85.9 28.8L88.3 25.3L90.8 26.3L93.2 34.7L95.7 31.2L98.1 40.8L100.6 33.0L103.0 29.1L105.5 32.0L107.9 29.7L110.4 29.6L112.8 35.5L115.3 41.3L117.7 42.0L120.2 40.3L122.6 47.8L125.1 47.8L127.5 44.1L129.9 49.1L132.4 40.7L134.9 40.1L137.3 42.1L139.8 39.5L142.2 34.2L144.7 35.1L147.1 30.5L149.6 26.6"/></svg><b>BOLD signal</b></div></div>
    </div>
    <div class="pipeline__panel" id="pipeline-panel-3" role="tabpanel" aria-labelledby="pipeline-tab-3" style="--c: var(--p3)">
      <p class="pipeline__heading"><b>3. Acquisition</b>: MR physics turns that signal into k-space samples</p>
      <div class="pipeline__body"><div class="pipeline__sequence"><b>fMRI sequence (example: EPI)</b><span>RF</span><svg viewBox="0 0 260 24" aria-hidden="true" style="--c:var(--p-text)"><path d="M4.0 12.0L18.0 12.0L18.0 12.0L19.2 12.0L20.5 11.9L21.8 11.8L23.0 12.0L24.2 12.8L25.5 14.1L26.8 14.4L28.0 12.0L29.2 7.2L30.5 3.6L31.8 5.2L33.0 12.0L34.2 18.8L35.5 20.4L36.8 16.8L38.0 12.0L39.2 9.6L40.5 9.9L41.8 11.2L43.0 12.0L44.2 12.2L45.5 12.1L46.8 12.0L48.0 12.0L256.0 12.0"/></svg><span>Slice select</span><svg viewBox="0 0 260 24" aria-hidden="true" style="--c:var(--p4)"><path d="M4 19H34l3 -14h16l3 14H84l3 -14h16l3 14H134l3 -14h16l3 14H256"/></svg><span>Phase encode</span><svg viewBox="0 0 260 24" aria-hidden="true" style="--c:var(--p5)"><path d="M4 12H46l7 -8l7 16l7 -8l7 -8l7 16l7 -8l7 -8l7 16l7 -8l7 -8l7 16l7 -8l7 -8l7 16l7 -8l7 -8l7 16l7 -8H214l4 -9l4 9H256"/></svg><span>Readout</span><svg viewBox="0 0 260 24" aria-hidden="true" style="--c:var(--p-text)"><path d="M4.0 12.0L150.0 12.0L150.0 12.0L151.1 12.0L152.2 12.0L153.3 12.0L154.4 12.0L155.5 12.1L156.6 12.2L157.7 12.2L158.8 12.0L159.8 11.7L160.9 11.5L162.0 11.5L163.1 12.0L164.2 12.8L165.3 13.4L166.4 13.2L167.5 12.0L168.6 10.2L169.7 9.0L170.8 9.5L171.9 12.0L173.0 15.4L174.1 17.4L175.2 16.3L176.2 12.0L177.3 6.8L178.4 4.0L179.5 5.9L180.6 12.0L181.7 18.7L182.8 21.8L183.9 19.0L185.0 12.0L186.1 5.0L187.2 2.2L188.3 5.3L189.4 12.0L190.5 18.1L191.6 20.0L192.7 17.2L193.8 12.0L194.8 7.7L195.9 6.6L197.0 8.6L198.1 12.0L199.2 14.5L200.3 15.0L201.4 13.8L202.5 12.0L203.6 10.8L204.7 10.6L205.8 11.2L206.9 12.0L208.0 12.5L209.1 12.5L210.2 12.3L211.2 12.0L212.3 11.8L213.4 11.8L214.5 11.9L215.6 12.0L216.7 12.0L217.8 12.0L218.9 12.0L220.0 12.0L256.0 12.0"/></svg></div><div class="pipeline__sampling"><b>k-space sampling</b><div><span><svg viewBox="0 0 80 80" aria-hidden="true"><path class="pipeline__draw" pathLength="1" style="--c:var(--p3)" d="M40.0 40.0L40.1 40.0L40.3 40.1L40.4 40.1L40.5 40.2L40.6 40.3L40.7 40.4L40.7 40.6L40.7 40.7L40.8 40.9L40.7 41.1L40.7 41.3L40.6 41.4L40.5 41.6L40.4 41.8L40.2 41.9L40.1 42.1L39.8 42.2L39.6 42.3L39.3 42.4L39.1 42.4L38.8 42.5L38.5 42.4L38.2 42.4L37.9 42.3L37.6 42.2L37.2 42.0L37.0 41.8L36.7 41.5L36.4 41.3L36.2 40.9L36.0 40.6L35.8 40.2L35.7 39.8L35.6 39.4L35.6 38.9L35.6 38.4L35.6 38.0L35.7 37.5L35.9 37.0L36.1 36.5L36.3 36.1L36.7 35.6L37.0 35.2L37.4 34.8L37.9 34.5L38.4 34.2L39.0 33.9L39.5 33.7L40.2 33.6L40.8 33.5L41.4 33.5L42.1 33.5L42.8 33.6L43.4 33.8L44.1 34.1L44.7 34.4L45.3 34.8L45.9 35.3L46.5 35.8L46.9 36.4L47.4 37.0L47.8 37.7L48.1 38.4L48.3 39.2L48.5 40.0L48.6 40.8L48.6 41.7L48.5 42.5L48.4 43.4L48.1 44.3L47.8 45.1L47.3 45.9L46.8 46.7L46.2 47.4L45.6 48.1L44.8 48.7L44.0 49.2L43.2 49.7L42.2 50.1L41.3 50.4L40.3 50.6L39.2 50.7L38.2 50.7L37.1 50.6L36.1 50.4L35.0 50.1L34.0 49.7L33.0 49.1L32.1 48.5L31.2 47.8L30.4 47.0L29.6 46.1L29.0 45.1L28.4 44.1L27.9 43.0L27.6 41.8L27.3 40.6L27.2 39.4L27.2 38.1L27.3 36.9L27.5 35.6L27.9 34.4L28.4 33.2L29.0 32.0L29.7 30.9L30.6 29.8L31.5 28.9L32.5 28.0L33.7 27.2L34.9 26.6L36.2 26.0L37.5 25.6L38.9 25.3L40.4 25.1L41.8 25.1L43.3 25.2L44.7 25.4L46.2 25.9L47.6 26.4L48.9 27.1L50.2 27.9L51.4 28.9L52.5 29.9L53.6 31.1L54.5 32.4L55.3 33.8L55.9 35.3L56.4 36.8L56.8 38.4L57.0 40.0L57.1 41.7L56.9 43.3L56.7 45.0L56.2 46.6L55.6 48.2L54.9 49.7L54.0 51.2L52.9 52.6L51.7 53.9L50.4 55.1L49.0 56.1L47.4 57.0L45.8 57.8L44.1 58.4L42.3 58.8L40.5 59.1L38.6 59.2L36.7 59.1L34.9 58.8L33.0 58.3L31.2 57.7L29.5 56.9L27.9 55.9L26.3 54.7L24.8 53.4L23.5 52.0L22.3 50.4L21.3 48.7L20.4 46.9L19.7 45.0L19.2 43.0L18.8 41.0L18.7 39.0L18.8 36.9L19.1 34.8L19.5 32.8L20.2 30.8L21.1 28.9L22.1 27.0L23.4 25.3L24.8 23.6L26.3 22.1L28.1 20.8L29.9 19.6L31.9 18.6L34.0 17.8L36.1 17.2L38.3 16.8L40.6 16.6L42.8 16.6L45.1 16.9L47.4 17.4L49.6 18.1L51.7 19.0L53.7 20.1L55.7 21.4L57.5 22.9L59.2 24.6L60.7 26.5L62.0 28.5L63.1 30.6L64.1 32.8L64.8 35.2L65.3 37.6L65.5 40.0L65.5 42.5L65.3 44.9L64.8 47.4L64.1 49.8L63.2 52.2L62.0 54.4L60.6 56.5L59.0 58.5L57.2 60.4L55.2 62.1L53.1 63.5L50.8 64.8L48.4 65.9L45.9 66.7L43.3 67.3L40.7 67.6L38.0 67.7L35.3 67.5L32.6 67.0L30.0 66.3L27.5 65.3L25.0 64.1L22.7 62.7L20.5 61.0L18.5 59.1L16.6 57.0L15.0 54.7L13.6 52.3L12.4 49.7L11.4 47.0L10.8 44.3L10.4 41.4L10.2 38.6L10.4 35.7L10.8 32.8L11.5 30.0L12.5 27.2L13.7 24.6L15.2 22.0L17.0 19.6L19.0 17.4L21.2 15.4L23.6 13.6L26.1 12.0L28.9 10.7L31.7 9.6L34.7 8.8L37.7 8.3L40.8 8.1L43.9 8.2L46.9 8.6L50.0 9.3L53.0 10.3L55.8 11.5L58.6 13.1L61.2 14.9L63.6 17.0L65.8 19.3L67.8 21.8L69.5 24.5L71.0 27.4L72.2 30.4L73.1 33.5L73.7 36.7L74.0 40.0"/></svg>Spiral</span><span><svg viewBox="0 0 80 80" aria-hidden="true"><path stroke="var(--p2)" d="M6.0 40.0L74.0 40.0M8.6 27.0L71.4 53.0M16.0 16.0L64.0 64.0M27.0 8.6L53.0 71.4M40.0 6.0L40.0 74.0M53.0 8.6L27.0 71.4M64.0 16.0L16.0 64.0M71.4 27.0L8.6 53.0"/></svg>Radial</span><span><svg viewBox="0 0 80 80" aria-hidden="true"><g style="fill:var(--p5);stroke:none"><circle cx="40.0" cy="40.0" r="3.0"/><circle cx="39.5" cy="40.4" r="3.0"/><circle cx="40.1" cy="38.7" r="2.9"/><circle cx="41.1" cy="41.5" r="2.9"/><circle cx="37.6" cy="39.6" r="2.9"/><circle cx="42.6" cy="38.4" r="2.8"/><circle cx="39.1" cy="43.5" r="2.8"/><circle cx="38.1" cy="36.3" r="2.8"/><circle cx="44.5" cy="41.6" r="2.8"/><circle cx="35.1" cy="42.0" r="2.7"/><circle cx="42.5" cy="34.6" r="2.7"/><circle cx="41.9" cy="46.2" r="2.7"/><circle cx="33.9" cy="36.5" r="2.6"/><circle cx="47.4" cy="38.4" r="2.6"/><circle cx="38.9" cy="31.4" r="2.6"/><circle cx="47.1" cy="46.0" r="2.5"/><circle cx="30.2" cy="40.4" r="2.5"/><circle cx="47.3" cy="32.7" r="2.5"/><circle cx="39.5" cy="50.9" r="2.5"/><circle cx="51.9" cy="41.6" r="2.4"/><circle cx="29.7" cy="47.1" r="2.4"/><circle cx="42.9" cy="27.3" r="2.3"/><circle cx="46.8" cy="51.8" r="2.3"/><circle cx="26.5" cy="35.7" r="2.3"/><circle cx="53.3" cy="33.8" r="2.3"/><circle cx="34.1" cy="54.0" r="2.2"/><circle cx="34.7" cy="25.2" r="2.2"/><circle cx="23.8" cy="44.3" r="2.2"/><circle cx="43.0" cy="57.6" r="2.1"/><circle cx="25.5" cy="28.7" r="2.1"/><circle cx="58.9" cy="38.4" r="2.1"/><circle cx="19.1" cy="38.1" r="1.9"/><circle cx="57.2" cy="27.0" r="1.9"/><circle cx="62.3" cy="46.1" r="1.8"/><circle cx="19.0" cy="50.8" r="1.8"/><circle cx="26.7" cy="62.7" r="1.7"/><circle cx="12.4" cy="43.4" r="1.6"/><circle cx="41.1" cy="68.8" r="1.6"/><circle cx="69.8" cy="41.5" r="1.5"/><circle cx="16.6" cy="59.4" r="1.5"/><circle cx="57.8" cy="65.9" r="1.4"/></g></svg>Sparse</span></div></div></div>
    </div>
    <div class="pipeline__panel is-active" id="pipeline-panel-4" role="tabpanel" aria-labelledby="pipeline-tab-4" style="--c: var(--p4)">
      <p class="pipeline__heading"><b>4. Reconstruction</b>: recover the spatiotemporal signal</p>
      <div class="pipeline__body pipeline__body--column"><div class="pipeline__item"><div class="pipeline__pictures"><img src="/images/pipeline/kspace.webp" width="85" height="88" alt="" loading="lazy" decoding="async"><img src="/images/pipeline/mask1.webp" width="58" height="90" alt="" loading="lazy" decoding="async"><img src="/images/pipeline/mask2.webp" width="51" height="90" alt="" loading="lazy" decoding="async"><img src="/images/pipeline/mask3.webp" width="48" height="90" alt="" loading="lazy" decoding="async"></div><b>Input</b><small>undersampled k-space over time</small></div><span class="pipeline__arrow" aria-hidden="true">→</span><div class="pipeline__item"><div class="pipeline__pictures"><img src="/images/pipeline/algorithm.webp" width="97" height="77" alt="" loading="lazy" decoding="async"></div><b>Algorithm</b></div><span class="pipeline__arrow" aria-hidden="true">→</span><div class="pipeline__item"><div class="pipeline__pictures"><img src="/images/pipeline/volumes.webp" width="288" height="104" alt="" loading="lazy" decoding="async"></div><b>Output</b><small>4D fMRI (3D + time)</small></div></div>
    </div>
    <div class="pipeline__panel" id="pipeline-panel-5" role="tabpanel" aria-labelledby="pipeline-tab-5" style="--c: var(--p5)">
      <p class="pipeline__heading"><b>5. Downstream uses</b>: what the images are for</p>
      <div class="pipeline__uses"><div><div class="pipeline__pictures"><img src="/images/pipeline/activation.webp" width="99" height="86" alt="" loading="lazy" decoding="async"></div><div><b>Activation analysis (GLM)</b><small>Statistical inference of task effects</small></div></div><div><div class="pipeline__pictures"><svg viewBox="0 0 84 80" aria-hidden="true"><path stroke="var(--p-text)" stroke-width="1.5" d="M12 30L28 10M28 10L50 14M50 14L70 28M70 28L74 50M74 50L58 70M58 70L34 68M34 68L12 54M12 54L12 30M12 30L38 36M28 10L38 36M50 14L38 36M38 36L54 46M70 28L54 46M74 50L54 46M58 70L54 46M34 68L38 36M12 54L38 36M34 68L54 46M50 14L54 46"/><g style="fill:var(--p3);stroke:none"><circle cx="12" cy="30" r="4.6"/><circle cx="28" cy="10" r="4.6"/><circle cx="50" cy="14" r="4.6"/><circle cx="70" cy="28" r="4.6"/><circle cx="74" cy="50" r="4.6"/><circle cx="58" cy="70" r="4.6"/><circle cx="34" cy="68" r="4.6"/><circle cx="12" cy="54" r="4.6"/><circle cx="38" cy="36" r="4.6"/><circle cx="54" cy="46" r="4.6"/></g></svg></div><div><b>Functional connectivity</b><small>Correlation and network analysis</small></div></div><div><div class="pipeline__pictures"><img src="/images/pipeline/brain2.webp" width="58" height="63" alt="" loading="lazy" decoding="async"><img src="/images/pipeline/scene.webp" width="60" height="64" alt="" loading="lazy" decoding="async"></div><div><b>Decoding (brain → stimulus)</b><small>Predict stimulus or behavior from brain activity</small></div></div><div><div class="pipeline__pictures"><img src="/images/pipeline/scene.webp" width="60" height="64" alt="" loading="lazy" decoding="async"><img src="/images/pipeline/brain2.webp" width="58" height="63" alt="" loading="lazy" decoding="async"></div><div><b>Encoding (stimulus → brain)</b><small>Predict brain activity from stimulus or features</small></div></div><div><div class="pipeline__pictures"><img src="/images/pipeline/clinical.webp" width="73" height="73" alt="" loading="lazy" decoding="async"></div><div><b>Clinical &amp; biomarkers</b><small>Diagnosis, prognosis, treatment monitoring</small></div></div></div>
    </div>
  </div>
  <p class="pipeline__goal"><strong>Reconstruction quality directly shapes all downstream inferences and decisions.</strong></p>
</figure>
</dialog>
</div>
<script>
(function () {
  // The two figures of the research interests: tabs, and motion only while on screen.
  document.querySelectorAll(".approach, .pipeline").forEach(function (figure) {
    const list = figure.querySelector("[role=tablist]");
    const tabs = Array.prototype.slice.call(list.querySelectorAll("[role=tab]"));
    list.hidden = false;
    figure.classList.add("is-ready");

    function show(tab) {
      tabs.forEach(function (other) {
        const on = other === tab;
        other.setAttribute("aria-selected", String(on));
        other.tabIndex = on ? 0 : -1;
        document.getElementById(other.getAttribute("aria-controls")).classList.toggle("is-active", on);
      });
    }

    tabs.forEach(function (tab, index) {
      tab.addEventListener("click", function () { show(tab); });
      tab.addEventListener("keydown", function (event) {
        const step = { ArrowLeft: -1, ArrowRight: 1 }[event.key];
        if (!step) return;
        const next = tabs[(index + step + tabs.length) % tabs.length];
        show(next);
        next.focus();
      });
    });

    new IntersectionObserver(function (entries) {
      figure.classList.toggle("is-playing", entries[entries.length - 1].isIntersecting);
    }).observe(figure);
  });

  // Each figure opens out of its small card, and goes back into it.
  document.querySelectorAll(".explainer").forEach(function (box) {
    const open = box.querySelector(".explainer__open");
    const thumb = box.querySelector(".explainer__thumb");
    const dialog = box.querySelector(".explainer__dialog");

    function move(opening) {
      if (!dialog.animate || window.matchMedia("(prefers-reduced-motion: reduce)").matches) return null;
      const from = thumb.getBoundingClientRect();
      const to = dialog.getBoundingClientRect();
      const small = {
        transform: "translate(" + (from.left + from.width / 2 - to.left - to.width / 2) + "px, " +
          (from.top + from.height / 2 - to.top - to.height / 2) + "px) scale(" + from.width / to.width + ")",
        opacity: 0
      };
      const full = { transform: "none", opacity: 1 };
      return dialog.animate(opening ? [small, full] : [full, small], {
        duration: opening ? 420 : 240,
        easing: opening ? "cubic-bezier(0.25, 0.8, 0.25, 1)" : "ease-in",
        fill: opening ? "none" : "forwards"
      });
    }

    function hide() {
      if (dialog.classList.contains("is-leaving")) return;
      const leaving = move(false);
      if (!leaving) {
        dialog.close();
        return;
      }
      dialog.classList.add("is-leaving");
      leaving.onfinish = function () { dialog.close(); };
    }

    open.addEventListener("click", function () {
      dialog.showModal();
      dialog.scrollTop = 0;
      move(true);
    });
    box.querySelector(".explainer__close").addEventListener("click", hide);
    dialog.addEventListener("click", function (event) {
      if (event.target !== dialog) return;
      const area = dialog.getBoundingClientRect();
      const inside = event.clientX >= area.left && event.clientX <= area.right &&
        event.clientY >= area.top && event.clientY <= area.bottom;
      if (!inside) hide();
    });
    dialog.addEventListener("cancel", function (event) {
      if (dialog.classList.contains("is-leaving")) return;
      event.preventDefault();
      hide();
    });
    dialog.addEventListener("close", function () {
      dialog.classList.remove("is-leaving");
      if (dialog.getAnimations) dialog.getAnimations().forEach(function (animation) { animation.cancel(); });
    });
  });
}());
</script>

- **Foundation models** for brain imaging
- fMRI based **brain decoding**
- Future extensions toward **non-invasive brain-computer interfaces**

I am also passionate about **open-source scientific software** and actively contribute to projects such as **[MRI-NUFFT](https://github.com/mind-inria/mri-nufft)** and **[SNAKE](https://github.com/mind-inria/snake-fmri)**. 

Before starting my PhD in France, I worked on spectral CT and low-field MRI Reconstruction at the Shenzhen Institutes of Advanced Technology (Chinese Academy of Sciences), supervised by Dr. Dong Liang and Dr. Yinsheng Li.

You can find my **[CV](/files/CV-Qiaoxin.pdf)**, my **[LinkedIn](https://www.linkedin.com/in/qiaoxin-li-37a177310/)**, and **[GitHub](https://github.com/joosenli)** here.


🧩Beyond research, I also enjoy a variety of activities that keep my life balanced and inspiring:

<section class="life-dashboard" aria-labelledby="life-dashboard-title">
  <details class="life-dashboard__egg">
    <summary>
      <h2 id="life-dashboard-title">Life Dashboard</h2>
      <span class="life-dashboard__spark" aria-hidden="true">✦</span>
    </summary>
    <p>Good ideas often flicker into view mid-run or beside a train window, then settle after a generous meal or a close conversation with nature.</p>
  </details>
  <div class="life-dashboard__grid">
    <button class="life-card life-card--button life-gallery__open" type="button" data-gallery="lens" aria-haspopup="dialog" aria-controls="life-gallery">
      {% assign cover = site.data.galleries.lens.photos | where: "cover", true | first %}
      <span class="life-card__photos" aria-hidden="true"><img src="{{ cover.file | split: '/' | last | prepend: '/images/galleries/covers/' }}" alt=""></span>
      <span class="life-card__icon" aria-hidden="true">📷</span>
      <span class="life-card__title">Lens</span>
      <span class="life-card__hint">light, details, quiet moments</span>
      <p>Still moved by slow sunrises, sudden rainbows, and quiet snow-capped mountains.</p>
      <span class="life-card__ref">Open photo wall</span>
    </button>
    <button class="life-card life-card--button life-gallery__open" type="button" data-gallery="travel" aria-haspopup="dialog" aria-controls="life-gallery">
      {% assign cover = site.data.galleries.travel.photos | where: "cover", true | first %}
      <span class="life-card__photos" aria-hidden="true"><img src="{{ cover.file | split: '/' | last | prepend: '/images/galleries/covers/' }}" alt=""></span>
      <span class="life-card__icon" aria-hidden="true">🚗</span>
      <span class="life-card__title">Roads</span>
      <span class="life-card__hint">travel, trains, open air</span>
      <p>Road trips, train windows, travel, and movies help me reset perspective after dense research weeks.</p>
      <span class="life-card__ref">Open photo wall</span>
    </button>
    <button class="life-card life-card--button life-gallery__open" type="button" data-gallery="kitchen" aria-haspopup="dialog" aria-controls="life-gallery">
      {% assign cover = site.data.galleries.kitchen.photos | where: "cover", true | first %}
      <span class="life-card__photos" aria-hidden="true"><img src="{{ cover.file | split: '/' | last | prepend: '/images/galleries/covers/' }}" alt=""></span>
      <span class="life-card__icon" aria-hidden="true">🍳</span>
      <span class="life-card__title">Kitchen</span>
      <span class="life-card__hint">small experiments, big appetite</span>
      <p>I like cooking because I like eating first, and the best recipes are often the ones that bring friends to the table.</p>
      <span class="life-card__ref">Open photo wall</span>
    </button>
    <button class="life-card life-card--button life-gallery__open" type="button" data-gallery="run" aria-haspopup="dialog" aria-controls="life-gallery">
      {% assign cover = site.data.galleries.run.photos | where: "cover", true | first %}
      <span class="life-card__photos" aria-hidden="true"><img src="{{ cover.file | split: '/' | last | prepend: '/images/galleries/covers/' }}" alt=""></span>
      <span class="life-card__icon" aria-hidden="true">🏃</span>
      <span class="life-card__title">Running</span>
      <span class="life-card__hint">rhythm, breath, distance</span>
      <p>Long-distance running gives me a steady rhythm and a quiet sense of vitality, from marathons to ordinary training days.</p>
      <span class="life-card__ref">Open photo wall</span>
    </button>
  </div>
</section>

<dialog class="kitchen-gallery" id="life-gallery" aria-labelledby="life-gallery-title">
  <div class="kitchen-gallery__panel">
    <header class="kitchen-gallery__header">
      <div>
        <h3 id="life-gallery-title">Photo Wall</h3>
        <p class="life-gallery__intro">A few small scenes, changing slowly.</p>
      </div>
      <button class="kitchen-gallery__close" type="button" aria-label="Close photo wall">×</button>
    </header>
    <div class="kitchen-gallery__stage">
      <div class="kitchen-gallery__photos" aria-live="polite"></div>
      <div class="life-gallery__viewer" hidden>
        <button class="life-gallery__viewer-close" type="button" aria-label="Close enlarged photo">×</button>
        <img src="" alt="">
        <div class="life-gallery__viewer-caption"></div>
      </div>
    </div>
  </div>
</dialog>

<script>
  (function () {
    const galleries = {{ site.data.galleries | jsonify }};

    const dialog = document.getElementById("life-gallery");
    if (!dialog) return;

    const title = dialog.querySelector("#life-gallery-title");
    const intro = dialog.querySelector(".life-gallery__intro");
    const wall = dialog.querySelector(".kitchen-gallery__photos");
    const viewer = dialog.querySelector(".life-gallery__viewer");
    const viewerImage = viewer.querySelector("img");
    const viewerCaption = viewer.querySelector(".life-gallery__viewer-caption");
    const viewerClose = viewer.querySelector(".life-gallery__viewer-close");
    const openButtons = document.querySelectorAll(".life-gallery__open");
    const closeButton = dialog.querySelector(".kitchen-gallery__close");
    const slotCount = 9;
    const swapMs = 2400;
    const fragmentRows = 4;
    const fragmentCols = 4;
    const assetVersion = "20260620";
    const layouts = ["layout-a", "layout-b", "layout-c"];
    const panel = dialog.querySelector(".kitchen-gallery__panel");
    const calm = window.matchMedia("(prefers-reduced-motion: reduce)");
    let pin = null;     // the map pin the open album came out of
    let flight = null;  // the dashboard photo on its way to the wall
    let lifted = null;  // the place on the wall of the photo that is enlarged
    let nextPhoto = slotCount;
    let timer = null;
    let activeGallery = null;

    function photoSrc(photo) {
      return photo.file + "?v=" + assetVersion;
    }

    function shuffledPhotos(photos) {
      const copy = photos.slice();
      for (let index = copy.length - 1; index > 0; index -= 1) {
        const swapIndex = Math.floor(Math.random() * (index + 1));
        const current = copy[index];
        copy[index] = copy[swapIndex];
        copy[swapIndex] = current;
      }
      return copy;
    }

    // Give the photo from the dashboard card the largest place on the wall and keep it there.
    function pinFirstPhoto() {
      const slots = Array.prototype.slice.call(wall.children);
      const area = function (slot) { return slot.offsetWidth * slot.offsetHeight; };
      const first = slots[0];
      const largest = slots.reduce(function (best, slot) { return area(slot) > area(best) ? slot : best; });
      const place = first.className;
      first.className = largest.className;
      largest.className = place;
      first.dataset.pinned = "true";
      return first;
    }

    function canAnimate() {
      return Boolean(panel.animate) && !calm.matches;
    }

    // Let the panel grow out of a map pin, or shrink back into it.
    function zoomPanel(source, opening) {
      const box = panel.getBoundingClientRect();
      const at = source.getBoundingClientRect();
      const origin = (at.left + at.width / 2 - box.left) + "px " + (at.top + at.height / 2 - box.top) + "px";
      const small = { transformOrigin: origin, transform: "scale(0.03)", opacity: 0.3 };
      const full = { transformOrigin: origin, transform: "scale(1)", opacity: 1 };
      return panel.animate(opening ? [small, full] : [full, small], {
        duration: opening ? 620 : 280,
        easing: opening ? "cubic-bezier(0.35, 0.7, 0.2, 1)" : "ease-in",
        fill: opening ? "none" : "forwards"
      });
    }

    function endFlight() {
      if (!flight) return;
      flight.copy.remove();
      flight.slot.classList.remove("is-awaited");
      flight = null;
    }

    // Fly the photo from the dashboard card to its place on the wall.
    function flyPhoto(cover, slot) {
      slot.style.animation = "none";
      const image = slot.querySelector("img");
      const from = cover.getBoundingClientRect();
      const to = image.getBoundingClientRect();
      if (!cover.naturalWidth || !to.width) return;
      image.loading = "eager";
      const scale = Math.min(to.width / cover.naturalWidth, to.height / cover.naturalHeight);
      const width = cover.naturalWidth * scale;
      const height = cover.naturalHeight * scale;
      const copy = cover.cloneNode();
      copy.className = "life-gallery__flight";
      dialog.appendChild(copy);
      slot.classList.add("is-awaited");
      const current = flight = { copy: copy, slot: slot };
      const place = function (left, top, w, h) {
        return { left: left + "px", top: top + "px", width: w + "px", height: h + "px" };
      };
      panel.animate([{ opacity: 0 }, { opacity: 1 }], { duration: 300, easing: "ease-out" });
      copy.animate([
        place(from.left, from.top, from.width, from.height),
        place(to.left + (to.width - width) / 2, to.top + (to.height - height) / 2, width, height)
      ], { duration: 650, easing: "cubic-bezier(0.3, 0.75, 0.2, 1)", fill: "forwards" }).onfinish = function () {
        const land = function () { if (flight === current) endFlight(); };
        if (image.complete) land();
        else image.onload = image.onerror = land;
      };
    }

    function renderPhotos(gallery, firstPhoto) {
      const count = Math.min(gallery.photos.length, slotCount);
      const layout = count < slotCount ? "layout-few" : layouts[Math.floor(Math.random() * layouts.length)];
      const others = shuffledPhotos(gallery.photos).filter(function (photo) { return photo !== firstPhoto; });
      const selectedPhotos = (firstPhoto ? [firstPhoto] : []).concat(others).slice(0, slotCount);
      wall.className = "kitchen-gallery__photos " + layout;
      wall.style.setProperty("--cols", count <= 3 ? count : Math.ceil(count / 2));
      wall.style.setProperty("--cols-narrow", Math.min(count, 2));
      wall.innerHTML = selectedPhotos.map(function (photo, index) {
        return [
          '<figure class="kitchen-photo kitchen-photo--' + index + '" style="--i:' + index + '" data-paused="false" data-photo-index="' + index + '">',
          '<img src="' + photoSrc(photo) + '" alt="' + gallery.altPrefix + ': ' + photo.label + ', ' + photo.location + '" loading="lazy">',
          '<figcaption><span>' + photo.label + '</span><small>' + photo.location + '</small></figcaption>',
          '</figure>'
        ].join("");
      }).join("");
      wall.querySelectorAll(".kitchen-photo").forEach(function (slot) {
        slot.addEventListener("mouseenter", function () {
          slot.dataset.paused = "true";
        });
        slot.addEventListener("mouseleave", function () {
          slot.dataset.paused = "false";
        });
        slot.addEventListener("click", function () {
          openViewer(slot);
        });
      });
      nextPhoto = selectedPhotos.length;
      wall.querySelectorAll(".kitchen-photo").forEach(function (slot, index) {
        slot.dataset.photoIndex = String(gallery.photos.indexOf(selectedPhotos[index]));
      });
      return firstPhoto ? pinFirstPhoto() : null;
    }

    // The photo as it is painted in its frame, without the empty bands beside it.
    function paintedBox(image) {
      const box = image.getBoundingClientRect();
      const scale = Math.min(box.width / image.naturalWidth, box.height / image.naturalHeight);
      const width = image.naturalWidth * scale;
      return {
        left: box.left + (box.width - width) / 2,
        top: box.top + (box.height - image.naturalHeight * scale) / 2,
        width: width
      };
    }

    // The transform that puts the enlarged photo exactly over its place on the wall.
    function wallTransform() {
      const image = lifted && lifted.querySelector("img");
      if (!canAnimate() || !image || !image.naturalWidth || image.src !== viewerImage.src) return null;
      const at = paintedBox(image);
      const to = viewerImage.getBoundingClientRect();
      if (!at.width || !to.width) return null;
      return "translate(" + (at.left - to.left) + "px, " + (at.top - to.top) + "px) scale(" + at.width / to.width + ")";
    }

    function stopViewerAnimations() {
      if (!viewer.getAnimations) return;
      viewer.getAnimations({ subtree: true }).forEach(function (animation) { animation.cancel(); });
    }

    function openViewer(slot) {
      const image = slot.querySelector("img");
      const caption = slot.querySelector("figcaption");
      if (!viewer.hidden) closeViewer();
      stopRotation();
      slot.dataset.paused = "true";
      lifted = slot;
      viewerImage.src = image.src;
      viewerImage.alt = image.alt;
      viewerCaption.innerHTML = caption.innerHTML;
      viewer.hidden = false;
      if (viewerImage.complete) liftPhoto();
      else viewerImage.onload = liftPhoto;
    }

    // Lift the photo off the wall and let it grow into the enlarged view.
    function liftPhoto() {
      viewerImage.onload = null;
      const start = wallTransform();
      if (!start) return;
      lifted.classList.add("is-awaited");
      viewerImage.animate([{ transform: start }, { transform: "none" }],
        { duration: 460, easing: "cubic-bezier(0.25, 0.8, 0.25, 1)" });
      viewer.animate([{ backgroundColor: "rgba(16, 20, 24, 0)" }, {}], { duration: 320, easing: "ease-out" });
      [viewerCaption, viewerClose].forEach(function (part) {
        part.animate([{ opacity: 0 }, { opacity: 1 }], { duration: 220, delay: 240, fill: "backwards" });
      });
    }

    // Put the photo back in its place on the wall, from wherever it is now.
    function returnPhoto() {
      if (viewer.classList.contains("is-leaving")) return;
      const transform = window.getComputedStyle(viewerImage).transform;
      const shade = window.getComputedStyle(viewer).backgroundColor;
      stopViewerAnimations();
      const end = wallTransform();
      if (!end) {
        closeViewer();
        return;
      }
      const timing = { duration: 320, easing: "cubic-bezier(0.4, 0, 0.2, 1)", fill: "forwards" };
      viewer.classList.add("is-leaving");
      viewer.animate([{ backgroundColor: shade }, { backgroundColor: "rgba(16, 20, 24, 0)" }], timing);
      [viewerCaption, viewerClose].forEach(function (part) {
        part.animate([{ opacity: 1 }, { opacity: 0 }], { duration: 120, fill: "forwards" });
      });
      viewerImage.animate([{ transform: transform }, { transform: end }], timing).onfinish = closeViewer;
    }

    function closeViewer() {
      viewer.hidden = true;
      viewer.classList.remove("is-leaving");
      stopViewerAnimations();
      if (lifted) lifted.classList.remove("is-awaited");
      lifted = null;
      viewerImage.onload = null;
      viewerImage.removeAttribute("src");
      wall.querySelectorAll(".kitchen-photo").forEach(function (slot) {
        slot.dataset.paused = "false";
      });
      if (dialog.open) startRotation();
    }

    function preloadPhoto(photo, callback) {
      const preloaded = new Image();
      preloaded.onload = function () {
        callback();
      };
      preloaded.onerror = function () {
        callback();
      };
      preloaded.src = photoSrc(photo);
    }

    function buildFragments(src) {
      const wrapper = document.createElement("div");
      wrapper.className = "kitchen-photo__shards";
      for (let row = 0; row < fragmentRows; row += 1) {
        for (let col = 0; col < fragmentCols; col += 1) {
          const tile = document.createElement("span");
          const x = fragmentCols === 1 ? 0 : (col / (fragmentCols - 1)) * 100;
          const y = fragmentRows === 1 ? 0 : (row / (fragmentRows - 1)) * 100;
          tile.className = "kitchen-photo__tile";
          tile.style.backgroundImage = 'url("' + src + '")';
          tile.style.backgroundPosition = x + "% " + y + "%";
          tile.style.animationDelay = ((row + col) * 0.035 + Math.random() * 0.08) + "s";
          wrapper.appendChild(tile);
        }
      }
      return wrapper;
    }

    function updateSlot(slot, photo, photoIndex, gallery) {
      if (slot.dataset.photoIndex === String(photoIndex)) return;
      slot.dataset.updating = "true";
      preloadPhoto(photo, function () {
        if (slot.dataset.paused === "true") {
          slot.dataset.updating = "false";
          return;
        }
        const image = slot.querySelector("img");
        const caption = slot.querySelector("figcaption");
        const nextSrc = photoSrc(photo);
        const fragments = buildFragments(nextSrc);

        slot.classList.add("is-fragmenting");
        slot.appendChild(fragments);
        window.requestAnimationFrame(function () {
          fragments.classList.add("is-visible");
        });
        window.setTimeout(function () {
          image.src = nextSrc;
          image.alt = gallery.altPrefix + ": " + photo.label + ", " + photo.location;
          caption.innerHTML = "<span>" + photo.label + "</span><small>" + photo.location + "</small>";
          slot.dataset.photoIndex = String(photoIndex);
          fragments.remove();
          slot.classList.remove("is-fragmenting");
          slot.dataset.updating = "false";
        }, 1050);
      });
    }

    function nextPhotoIndexFor(slot, gallery, reservedIndexes) {
      let attempts = 0;
      let photoIndex = nextPhoto % gallery.photos.length;
      while ((slot.dataset.photoIndex === String(photoIndex) || reservedIndexes.indexOf(String(photoIndex)) !== -1) &&
        attempts < gallery.photos.length) {
        nextPhoto += 1;
        photoIndex = nextPhoto % gallery.photos.length;
        attempts += 1;
      }
      nextPhoto += 1;
      return photoIndex;
    }

    function rotatePhotos() {
      if (!activeGallery) return;
      const slots = Array.prototype.slice.call(wall.querySelectorAll(".kitchen-photo"));
      const visibleIndexes = slots.map(function (slot) {
        return slot.dataset.photoIndex;
      });
      const available = slots.filter(function (slot) {
        return slot.dataset.paused !== "true" &&
          slot.dataset.pinned !== "true" &&
          slot.dataset.updating !== "true" &&
          !slot.querySelector(".kitchen-photo__shards");
      });
      if (!available.length) return;
      const shuffledSlots = shuffledPhotos(available);
      const updateCount = Math.min(available.length, 3);
      const reservedIndexes = visibleIndexes.slice();
      for (let index = 0; index < updateCount; index += 1) {
        const slot = shuffledSlots[index];
        const photoIndex = nextPhotoIndexFor(slot, activeGallery, reservedIndexes);
        if (reservedIndexes.indexOf(String(photoIndex)) !== -1) continue;
        reservedIndexes.push(String(photoIndex));
        updateSlot(slot, activeGallery.photos[photoIndex], photoIndex, activeGallery);
      }
    }

    function startRotation() {
      if (timer || !activeGallery || activeGallery.photos.length <= slotCount) return;
      timer = window.setInterval(rotatePhotos, swapMs);
    }

    function stopRotation() {
      if (!timer) return;
      window.clearInterval(timer);
      timer = null;
    }

    function openGallery(gallery, firstPhoto, cover) {
      stopRotation();
      activeGallery = gallery;
      title.textContent = gallery.title;
      intro.textContent = gallery.intro;
      if (typeof dialog.showModal === "function") {
        dialog.showModal();
      } else {
        dialog.setAttribute("open", "");
      }
      const slot = renderPhotos(gallery, firstPhoto);
      if (canAnimate()) {
        if (pin) zoomPanel(pin, true);
        else if (slot) flyPhoto(cover, slot);
      }
      startRotation();
    }

    function hideGallery() {
      if (!pin || !canAnimate()) {
        dialog.close();
      } else if (!dialog.classList.contains("is-leaving")) {
        dialog.classList.add("is-leaving");
        zoomPanel(pin, false).onfinish = function () { dialog.close(); };
      }
    }

    openButtons.forEach(function (button) {
      button.addEventListener("click", function () {
        const gallery = galleries[button.dataset.gallery];
        if (!gallery) return;
        const cover = button.querySelector(".life-card__photos").lastElementChild;
        const name = cover.src.split("/").pop();
        pin = null;
        openGallery(gallery, gallery.photos.find(function (photo) { return photo.file.split("/").pop() === name; }), cover);
      });
    });

    closeButton.addEventListener("click", hideGallery);

    dialog.addEventListener("click", function (event) {
      if (event.target === dialog) hideGallery();
    });

    viewer.addEventListener("click", function (event) {
      if (event.target === viewer) returnPhoto();
    });

    viewerClose.addEventListener("click", returnPhoto);

    dialog.addEventListener("cancel", function (event) {
      // Escape puts the photo back; a second one closes the wall, even while the photo is still on its way.
      if (!viewer.hidden && !viewer.classList.contains("is-leaving")) {
        event.preventDefault();
        returnPhoto();
      } else if (pin && canAnimate()) {
        event.preventDefault();
        hideGallery();
      }
    });

    dialog.addEventListener("close", function () {
      closeViewer();
      stopRotation();
      endFlight();
      dialog.classList.remove("is-leaving");
      if (panel.getAnimations) panel.getAnimations().forEach(function (animation) { animation.cancel(); });
    });

    // Life Dashboard: fade one card at a time to its next cover photo.
    function startCovers() {
      if (window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
      const dashboard = document.querySelector(".life-dashboard__grid");
      const cards = Array.prototype.map.call(openButtons, function (button) {
        return {
          button: button,
          frame: button.querySelector(".life-card__photos"),
          covers: galleries[button.dataset.gallery].photos.filter(function (photo) { return photo.cover; }),
          index: 0
        };
      });
      let turn = 0;
      let visible = false;

      new IntersectionObserver(function (entries) {
        visible = entries[entries.length - 1].isIntersecting;
      }).observe(dashboard);

      window.setInterval(function () {
        if (!visible || document.hidden || dialog.open) return;
        const card = cards[turn];
        turn = (turn + 1) % cards.length;
        if (card.covers.length < 2 || card.button.matches(":hover, :focus-visible")) return;
        card.index = (card.index + 1) % card.covers.length;
        const next = new Image();
        next.alt = "";
        next.className = "is-entering";
        next.onload = function () {
          card.frame.appendChild(next);
          next.getBoundingClientRect();
          next.classList.remove("is-entering");
          window.setTimeout(function () {
            while (card.frame.firstElementChild !== next) card.frame.firstElementChild.remove();
          }, 1400);
        };
        next.src = "/images/galleries/covers/" + card.covers[card.index].file.split("/").pop();
      }, 2500);
    }

    // Footprint map: photos whose location ends with a pin's country open as that country's album.
    function linkMap() {
      const albums = document.querySelector(".connect-map__albums");
      const seen = {};
      const photos = [].concat(galleries.travel.photos, galleries.lens.photos, galleries.run.photos)
        .filter(function (photo) {
          if (seen[photo.file]) return false;
          seen[photo.file] = true;
          return true;
        });

      Array.prototype.map.call(document.querySelectorAll(".connect-map__marker"), function (marker) {
        const country = marker.dataset.label;
        return {
          marker: marker,
          country: country,
          photos: photos.filter(function (photo) { return photo.location.endsWith(country); })
        };
      }).filter(function (album) {
        return album.photos.length;
      }).sort(function (a, b) {
        return b.photos.length - a.photos.length;
      }).forEach(function (album) {
        const total = album.photos.length + (album.photos.length === 1 ? " photo" : " photos");
        const open = function (event) {
          // Out of the pin when it is on screen, otherwise out of the button.
          const at = album.marker.getBoundingClientRect();
          pin = at.bottom > 0 && at.top < window.innerHeight ? album.marker : event.currentTarget;
          openGallery({
            title: album.country,
            intro: total + ". Click one to enlarge.",
            altPrefix: "Photograph",
            photos: album.photos
          });
        };
        album.marker.classList.add("connect-map__marker--album");
        album.marker.dataset.note += " · " + total;
        album.marker.addEventListener("click", open);

        const button = document.createElement("button");
        button.type = "button";
        button.textContent = album.country + " ";
        button.setAttribute("aria-label", album.country + ", " + total);
        button.setAttribute("aria-haspopup", "dialog");
        const number = document.createElement("small");
        number.textContent = album.photos.length;
        button.appendChild(number);
        button.addEventListener("click", open);
        albums.appendChild(button);
        albums.hidden = false;
      });
    }

    startCovers();
    document.addEventListener("DOMContentLoaded", linkMap);
  }());
</script>

<section class="news-board" aria-labelledby="-news">
  <div class="news-board__title-row">
    <h1 id="-news">📣 News</h1>
    <span class="news-board__updated">Updated December 2026</span>
  </div>

  <div class="news-board__featured">
    <article class="news-card news-card--highlight">
      <span class="news-card__tag">Paper Acceptance</span>
      <time datetime="2026-12">2026.12</time>
      <h2>Fourier-Dual Gaussians accepted to ICLR 2027</h2>
      <p><strong>Fourier-Dual Gaussian Representations for 3D Non-Cartesian Parallel MRI Reconstruction</strong> was accepted by <strong>ICLR 2027</strong>. It fits continuous Gaussians directly to raw k-space, with no grid, NUFFT, or rasterization.</p>
      <a href="https://arxiv.org/pdf/2612.26308">Paper</a>
      <a href="https://github.com/JoosenLi/FD-Gauss">Code</a>
      <a href="https://www.youtube.com/watch?v=Wu0EPk1r2b4">Video</a>
    </article>

    <article class="news-card news-card--highlight">
      <span class="news-card__tag">Paper Acceptance</span>
      <time datetime="2026-05">2026.05</time>
      <h2>Submission early accepted to MICCAI 2026</h2>
      <p><strong>DD-INR: Dynamics-Driven Implicit Neural Representation for Accelerated Whole-Brain Functional MRI Reconstruction</strong> was early accepted by <strong>MICCAI 2026</strong> (top 9%).</p>
      <a href="https://papers.miccai.org/miccai-2026/paper/2792_paper.pdf">Paper</a>
      <a href="http://github.com/JoosenLi/DD-INR">Code</a>
    </article>

    {% comment %}
      Events: set data-event-start / data-event-end and wrap the verb in <span data-past="attended">will attend</span>.
      The card is tagged "Upcoming", then "Happening now", and moves to Earlier Updates the day after it ends.
    {% endcomment %}
    <article class="news-card" data-event-start="2026-08-31" data-event-end="2026-09-04">
      <span class="news-card__tag">Workshop</span>
      <time datetime="2026-08">2026.08</time>
      <h2>AIDAS and ADAC Workshops in Cologne</h2>
      <p>I <span data-past="attended">will attend</span> the <strong>AIDAS Workshop</strong> and <strong>ADAC Workshop</strong> in <strong>Cologne</strong> from <strong>August 31–September 4</strong>.</p>
      <a href="https://adac.ornl.gov/19th-adac-symposium-workshop-august-31-september-3-2026/">ADAC workshop</a>
    </article>

  </div>

  <details class="news-board__archive">
    <summary>
      <span>Earlier Updates</span>
      <span>8 items</span>
    </summary>
    <ol class="news-timeline">
      <li>
        <time datetime="2026-07">2026.07</time>
        <span>I attended the <strong>NeuroHack Workshop</strong> at the <strong>University of Washington, Seattle</strong> from <strong>July 12–25</strong>. <a href="https://neurohackademy.org/">[website]</a></span>
      </li>
      <li>
        <time datetime="2026-05">2026.05</time>
        <span>I attended <strong>ISMRM 2026</strong> in <strong>Cape Town</strong> from <strong>May 7–19</strong>. <a href="http://echo.ismrm.org/p/ISMRM2026/452-02-006">[abstract]</a></span>
      </li>
      <li>
        <time datetime="2026-04">2026.04</time>
        <span>My Master’s research on INR for sequential-scanning dual-energy CT imaging was accepted by <strong>IEEE TRPMS</strong> and is available online. <a href="https://ieeexplore.ieee.org/document/11505967">[paper]</a></span>
      </li>
      <li>
        <time datetime="2026-02">2026.02</time>
        <span>Received <strong>Educational Stipend Award</strong>, ISMRM 2026.</span>
      </li>
      <li>
        <time datetime="2026-02">2026.02</time>
        <span>Our work <strong><em>Temporal Attention-Induced Scan-Specific fMRI Reconstruction Meets Time-Varying Trajectories</em></strong> was accepted as a <strong>PowerPitch Oral</strong> at <strong>ISMRM 2026</strong>. <a href="http://echo.ismrm.org/p/ISMRM2026/452-02-006">[abstract]</a></span>
      </li>
      <li>
        <time datetime="2025-09">2025.09</time>
        <span>Joined the <strong>MIND Team at CEA / Inria</strong> as a PhD researcher.</span>
      </li>
      <li>
        <time datetime="2025-05">2025.05</time>
        <span>Presented work on improved <strong>spectral CT reconstruction</strong> at <strong>Fully3D 2025 (Oral)</strong>.</span>
      </li>
      <li>
        <time datetime="2024-05">2024.05</time>
        <span>Presented work on <strong>sequentially-scanning DECT imaging</strong> and received <strong>Best Paper Finalist (Top 2%)</strong> and <strong>Student Travel Grant</strong> at <strong>ISBI 2024</strong>.</span>
      </li>
    </ol>
  </details>
</section>

<script>
  (function () {
    const board = document.querySelector(".news-board");
    const timeline = board.querySelector(".news-timeline");
    const now = new Date();
    const today = [now.getFullYear(), now.getMonth() + 1, now.getDate()].map(function (part) {
      return String(part).padStart(2, "0");
    }).join("-");

    function archive(card) {
      const time = card.querySelector("time");
      const item = document.createElement("li");
      const text = document.createElement("span");
      card.querySelectorAll("[data-past]").forEach(function (verb) {
        verb.replaceWith(verb.dataset.past);
      });
      text.append.apply(text, card.querySelector("p").childNodes);
      card.querySelectorAll(":scope > a").forEach(function (link) {
        link.textContent = "[" + link.textContent + "]";
        text.append(" ", link);
      });
      item.append(time, text);
      const older = Array.prototype.find.call(timeline.children, function (other) {
        return other.querySelector("time").getAttribute("datetime") <= time.getAttribute("datetime");
      });
      timeline.insertBefore(item, older || null);
      card.remove();
    }

    board.querySelectorAll(".news-card[data-event-end]").forEach(function (card) {
      if (today > card.dataset.eventEnd) {
        archive(card);
      } else {
        const tag = card.querySelector(".news-card__tag");
        tag.textContent = (today < card.dataset.eventStart ? "Upcoming · " : "Happening now · ") + tag.textContent;
      }
    });
    board.querySelector(".news-board__archive summary span:last-child").textContent = timeline.children.length + " items";
    Array.prototype.forEach.call(timeline.children, function (item, index) {
      item.style.setProperty("--i", index);
    });

    // Slide the archive open and closed; without this it still opens, just at once.
    const archiveBox = board.querySelector(".news-board__archive");
    const summary = archiveBox.querySelector("summary");
    let slide = null;
    summary.addEventListener("click", function (event) {
      if (!archiveBox.animate || window.matchMedia("(prefers-reduced-motion: reduce)").matches) return;
      event.preventDefault();
      const opening = !archiveBox.open || archiveBox.classList.contains("is-closing");
      const from = archiveBox.offsetHeight;
      if (slide) slide.cancel();
      archiveBox.open = true;
      archiveBox.classList.toggle("is-closing", !opening);
      const borders = archiveBox.offsetHeight - archiveBox.clientHeight;
      const to = opening ? archiveBox.offsetHeight : summary.offsetHeight + borders;
      archiveBox.style.overflow = "hidden";
      slide = archiveBox.animate(
        { height: [from + "px", to + "px"] },
        { duration: opening ? 650 : 320, easing: "cubic-bezier(0.3, 0.7, 0.2, 1)" }
      );
      slide.onfinish = function () {
        slide = null;
        archiveBox.style.overflow = "";
        archiveBox.classList.remove("is-closing");
        if (!opening) archiveBox.open = false;
      };
    });
  }());
</script>

---

# 📝 Publications

### MR Imaging

<div class="publication-feature">
<a class="publication-poster" href="{{ '/images/Fourier-Dual-Gaussian.jpg' | relative_url }}" aria-label="Enlarge the Fourier-Dual Gaussian poster" aria-haspopup="dialog">
  <img src="{{ '/images/Fourier-Dual-Gaussian.jpg' | relative_url }}" alt="Fourier-Dual Gaussian illustrated overview: fitting 3D Gaussians directly to raw k-space for non-Cartesian parallel MRI reconstruction, ICLR 2027." width="1672" height="941" loading="lazy" decoding="async">
</a>
<p class="publication-feature__text">
<strong>Fourier-Dual Gaussian Representations for 3D Non-Cartesian Parallel MRI Reconstruction</strong><br>
<strong>Qiaoxin Li</strong>, Pierre-Antoine Comby, Wenqi Huang, Chaithya Giliyar Radhakrishna, Philippe Ciuciu<br>
<em>ICLR 2027</em><br>
<a href="https://arxiv.org/pdf/2612.26308">[paper]</a> <a href="https://github.com/JoosenLi/FD-Gauss">[code]</a> <a href="https://www.youtube.com/watch?v=Wu0EPk1r2b4" data-video="Wu0EPk1r2b4" aria-haspopup="dialog">[video]</a>
</p>
</div>

<dialog class="publication-player" aria-label="Fourier-Dual Gaussian video">
  <button type="button" class="publication-lightbox__close" aria-label="Close video">&times;</button>
  <div class="publication-player__frame"></div>
</dialog>
<script>
(() => {
  // The YouTube player loads only after a click, so visitors who don't watch load nothing from YouTube.
  const dialog = document.querySelector('.publication-player');
  const frame = dialog.querySelector('.publication-player__frame');
  document.querySelector('.publication-feature [data-video]').addEventListener('click', (event) => {
    if (event.ctrlKey || event.metaKey || event.shiftKey) return;
    event.preventDefault();
    const player = document.createElement('iframe');
    player.src = `https://www.youtube-nocookie.com/embed/${event.currentTarget.dataset.video}?autoplay=1&rel=0`;
    player.title = 'Fourier-Dual Gaussian video';
    player.allow = 'autoplay; encrypted-media; picture-in-picture; fullscreen';
    player.referrerPolicy = 'strict-origin-when-cross-origin';
    player.allowFullscreen = true;
    frame.replaceChildren(player);
    dialog.showModal();
  });
  dialog.querySelector('button').addEventListener('click', () => dialog.close());
  dialog.addEventListener('click', (event) => {
    if (event.target === dialog) dialog.close();
  });
  dialog.addEventListener('close', () => frame.replaceChildren());
})();
</script>

<div class="publication-feature">
<a class="publication-poster" href="{{ '/images/DD-INR.png' | relative_url }}" aria-label="Enlarge the DD-INR poster" aria-haspopup="dialog">
  <img src="{{ '/images/DD-INR.png' | relative_url }}" alt="DD-INR illustrated overview: dynamics-driven reconstruction for accelerated whole-brain functional MRI, MICCAI 2026." width="1672" height="941" loading="lazy" decoding="async">
</a>
<p class="publication-feature__text">
<strong>DD-INR: Dynamics-Driven Implicit Neural Representation for Accelerated Whole-Brain Functional MRI Reconstruction</strong><br>
<strong>Qiaoxin Li</strong>, Caini Pan, Pierre-Antoine Comby, Chaithya Giliyar Radhakrishna, Philippe Ciuciu<br>
<em>MICCAI 2026</em><br>
<a href="https://papers.miccai.org/miccai-2026/paper/2792_paper.pdf">[Paper]</a> <a href="http://github.com/JoosenLi/DD-INR">[code]</a>
</p>
</div>

<dialog class="publication-lightbox" aria-label="DD-INR poster">
  <button type="button" class="publication-lightbox__close" aria-label="Close poster">&times;</button>
  <img src="{{ '/images/DD-INR.png' | relative_url }}" alt="DD-INR illustrated research overview." loading="lazy">
</dialog>
<script>
(() => {
  const dialog = document.querySelector('.publication-lightbox');
  document.addEventListener('click', (event) => {
    const trigger = event.target.closest('.publication-poster');
    if (!trigger) return;
    event.preventDefault();
    event.stopPropagation(); // the theme's own image viewer would open behind this one
    const thumbnail = trigger.querySelector('img');
    const enlarged = dialog.querySelector('img');
    enlarged.src = trigger.href;
    enlarged.alt = thumbnail.alt;
    dialog.setAttribute('aria-label', thumbnail.alt);
    dialog.showModal();
    // Grow out of the thumbnail while the picture comes into focus (see poster-focus in _page.scss).
    const from = thumbnail.getBoundingClientRect();
    const to = enlarged.getBoundingClientRect();
    if (!dialog.animate || !to.width || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
    const frame = dialog.getBoundingClientRect();
    dialog.animate([{
      transformOrigin: `${to.left - frame.left}px ${to.top - frame.top}px`,
      transform: `translate(${from.left - to.left}px, ${from.top - to.top}px) scale(${from.width / to.width})`,
      backgroundColor: 'transparent',
    }, {
      offset: 0.4,
      backgroundColor: 'transparent',
    }, {
      transformOrigin: `${to.left - frame.left}px ${to.top - frame.top}px`,
      transform: 'none',
      backgroundColor: getComputedStyle(dialog).backgroundColor,
    }], { duration: 500, easing: 'cubic-bezier(0.25, 0.8, 0.25, 1)' });
  }, true);
  dialog.querySelector('button').addEventListener('click', () => dialog.close());
  dialog.addEventListener('click', (event) => {
    if (event.target === dialog) dialog.close();
  });
})();
</script>

**Continuous Representation Before Reconstruction: An Analytical Framework for 3D Parallel MRI Simulation**  
**Qiaoxin Li**, Pierre-Antoine Comby, Chaithya Giliyar Radhakrishna, Philippe Ciuciu  
*arXiv preprint, 2026* [[paper]](https://arxiv.org/pdf/2612.26304)

**Temporal Attention-Induced Scan-Specific fMRI Reconstruction Meets Time-Varying Trajectories**  
**Qiaoxin Li**, Caini Pan, Pierre-Antoine Comby, Chaithya Giliyar Radhakrishna, Philippe Ciuciu  
*ISMRM 2026 – PowerPitch Oral* [[abstract]](http://echo.ismrm.org/p/ISMRM2026/452-02-006)

---

### CT Imaging

**Sequential-Scanning Dual-Energy CT Imaging Using High Temporal Resolution Image Reconstruction and Error-Compensated Material Basis Image Generation**  
**Qiaoxin Li**, Dong Liang, Yinsheng Li  
*Fully3D 2025 – Oral*

<div class="publication-feature">
<a class="publication-poster" href="{{ '/images/ACCELERATION.png' | relative_url }}" aria-label="Enlarge the ACCELERATION poster" aria-haspopup="dialog">
  <img src="{{ '/images/ACCELERATION.png' | relative_url }}" alt="ACCELERATION illustrated overview of sequential-scanning dual-energy CT reconstruction and material basis generation." width="1672" height="941" loading="lazy" decoding="async">
</a>
<p class="publication-feature__text">
<strong>ACCELERATION: Sequential-scanning Dual-Energy Computed Tomography Imaging Using High Temporal Image Reconstruction and Temporal Extrapolation</strong><br>
<strong>Qiaoxin Li</strong>, Dong Liang, Yinsheng Li<br>
<em>ISBI 2024 – Best Paper Finalist (Top 2%)</em><br>
<a href="https://ieeexplore.ieee.org/document/10635705">[paper]</a>
</p>
</div>

**Sequential-Scanning Dual-Energy CT Imaging Using High Temporal Resolution Image Reconstruction and Error-Compensated Material Basis Image Generation**  
**Qiaoxin Li**, Ruifeng Chen, Peng Wang, Guotao Quan, Yanfeng Du, Dong Liang, Yinsheng Li  
*IEEE TRPMS*  
[[paper]](https://ieeexplore.ieee.org/document/11505967)

---

# 🏆 Honors and Awards

- **2026** — Educational Stipend Award, **ISMRM 2026**, Cape Town  
- **2024** — Best Paper Finalist (Top 2%), **ISBI 2024**, Athens  
- **2024** — Student Travel Grant, **ISBI 2024**, Athens  
- **2024** — Oral Academic Presentation Second Prize, **China BME Conference**, Shenzhen  
- **2021** — Second Prize, **National College Mathematics Competition**, Chinese Mathematical Society  
- **2020** — Second Place, **World Artificial Intelligence Innovation Application Competition**, Zhengzhou

---

# 🎓 Educations

**PhD in Medical Imaging**  
Université Paris-Saclay, Saclay, France  
*2025 – Present*

Thesis:  
*Deep Learning for High-Resolution 11.7 Tesla Functional Brain MRI Reconstruction*

---

**M.Eng in Computer Science**  
University of Chinese Academy of Sciences  
<!-- Shenzhen Institutes of Advanced Technology, Chinese Academy of Sciences   -->
*2022 – 2025*

Thesis:  
*High Temporal Resolution CT Imaging Using Deep Learning Methods*

---

**B.Sc. in Computational Mathematics**  
Henan University  
*2018 – 2022*

Thesis:  
*A Variational Model for Removing Concentric Ring Artifacts from CT Images*

---

<section class="connect-map" aria-labelledby="connect-map-title">
  <div class="connect-map__header">
    <h2 id="connect-map-title">Looking forward to our connection 🌍</h2>
  </div>
  <div class="connect-map__legend" aria-label="Map legend">
    <span><i class="connect-map__dot connect-map__dot--home"></i>Home / lived</span>
    <span><i class="connect-map__dot connect-map__dot--work"></i>Study / work</span>
    <span><i class="connect-map__dot connect-map__dot--visited"></i>Visited</span>
    <span><i class="connect-map__dot connect-map__dot--upcoming"></i>Upcoming visit</span>
  </div>
  <div class="connect-map__canvas" role="img" aria-label="World map showing visited and upcoming connection locations">
    <img src="/images/global_map.png" alt="Hand-drawn world map">

    <span class="connect-map__marker connect-map__marker--home" style="--x: 78.0%; --y: 37.5%;" data-label="China" data-note="born / lived"></span>
    <span class="connect-map__marker connect-map__marker--visited" style="--x: 59.6%; --y: 51.8%;" data-label="United Arab Emirates" data-note="visited"></span>
    <span class="connect-map__marker connect-map__marker--visited" style="--x: 58.8%; --y: 50.9%;" data-label="Qatar" data-note="visited"></span>
    <span class="connect-map__marker connect-map__marker--work" style="--x: 45.5%; --y: 38.4%;" data-label="France" data-note="study / work"></span>
    <span class="connect-map__marker connect-map__marker--visited" style="--x: 52.8%; --y: 42.0%;" data-label="Greece" data-note="visited"></span>
    <span class="connect-map__marker connect-map__marker--visited" style="--x: 47.2%; --y: 35.6%;" data-label="Netherlands" data-note="visited"></span>
    <span class="connect-map__marker connect-map__marker--visited" style="--x: 50.5%; --y: 36.6%;" data-label="Germany" data-note="visited"></span>
    <span class="connect-map__marker connect-map__marker--visited" style="--x: 49.0%; --y: 40.5%;" data-label="Italy" data-note="visited"></span>
    <span class="connect-map__marker connect-map__marker--visited" style="--x: 43.9%; --y: 43.1%;" data-label="Spain" data-note="visited"></span>
    <span class="connect-map__marker connect-map__marker--visited" style="--x: 48.0%; --y: 46.3%;" data-label="Tunisia" data-note="visited"></span>
    <span class="connect-map__marker connect-map__marker--visited" style="--x: 51.2%; --y: 76.5%;" data-label="South Africa" data-note="visited"></span>
    <span class="connect-map__marker connect-map__marker--visited" style="--x: 13.2%; --y: 30.4%;" data-label="United States" data-note="visited"></span>
  </div>
  <div class="connect-map__albums" role="group" aria-label="Photo albums by country" hidden>
    <span>Open a photo album:</span>
  </div>
</section>

<span class='anchor' id='blog'></span>

<!-- # ✏️ Blog

I occasionally write about:

- 🧠deep learning in medical imaging
- 📷 Photography
- 🍳 Cooking
- ✈️ Travel

Posts will appear here soon. -->
