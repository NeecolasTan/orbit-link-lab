# Satellite RF Communications and Ground Network Simulator

## 1. Project mission

Develop a modular, interactive satellite RF communications and ground network simulation platform that serves primarily as a structured educational engineering project and secondarily as a professional, publicly accessible portfolio project.

The objective is to develop a comprehensive understanding of spacecraft RF communications, orbital geometry, antenna systems, digital communications, signal processing, ground station operations, and end-to-end mission communications.

The completed application should allow users to configure fleets of satellites orbiting Earth, establish communications with geographically distributed ground stations, simulate realistic RF channel conditions, and investigate how individual engineering parameters affect communications performance.

Conceptually, the project should combine selected capabilities of Ansys STK Communications, GNU Radio, MATLAB Satellite Communications Toolbox, and satellite network simulators into a simplified, educational, browser-accessible engineering environment.

Prioritize engineering understanding, mathematical correctness, numerical validation, reproducibility, and incremental learning over rapid feature generation.

The simulator should be the cumulative output of my RF engineering curriculum, rather than the simulator itself being the curriculum.

## 2. My background and learning objectives

I am a spacecraft Hardware-in-the-Loop engineer with professional experience in spacecraft electrical integration and testing, avionics, RF ground chains, S-band and L-band communications, CCSDS, telemetry and commanding, Python, Linux, networking, and automated test infrastructure.

I am developing additional expertise in spacecraft simulation, Rust, embedded systems, and real-time software.

This project is intended to complement my other educational repositories, including spacecraft dynamics/GNC simulation and embedded STM32 avionics development.

I want to progress beyond operating and integrating RF equipment toward independently understanding, implementing, debugging, and validating the engineering principles behind spacecraft communications systems.

Assume that I have an engineering background but require structured instruction in RF theory, communications mathematics, antenna systems, and digital signal processing.

Prioritize spacecraft telemetry, tracking, and command (TT&C) applications before expanding into broadband satellite networking.

## 3. Existing repository analysis

Before establishing the implementation architecture, inspect my other accessible educational repositories to understand:

- Repository organization and naming conventions.
- Existing programming languages and technology choices.
- Documentation structure.
- Learning progression and educational methodology.
- Existing mathematical models and simulation utilities.
- Configuration and data export conventions.
- Testing and validation strategies.
- AI-assisted development workflows.
- Existing AGENTS.md files, skills, instructions, and project planning documents.

Identify opportunities to maintain consistency across my educational projects and reuse appropriate components, particularly orbital mechanics, numerical simulation, visualization, and configuration utilities.

Do not modify my other repositories.

If repository access is unavailable, explicitly document that limitation and proceed with provisional recommendations rather than inventing repository contents.

## 4. Intended simulation capabilities

### 4.1 Orbital mechanics and constellation simulation

Support:

- Configurable individual satellites and satellite constellations.
- Configurable Keplerian orbital elements.
- Circular, elliptical, polar, inclined, and equatorial orbits.
- LEO, MEO, and GEO mission scenarios.
- Orbit propagation and Earth rotation.
- ECI, ECEF, and local ground station coordinate transformations.
- Satellite position, velocity, range, and range rate calculations.
- Configurable simulation epochs and time steps.
- Simulation playback, pause, acceleration, and timeline navigation.
- Optional TLE ingestion and SGP4 propagation in later milestones.
- Interactive three-dimensional Earth and orbital visualization.

Begin with analytically understandable orbital models before introducing higher-fidelity perturbations.

### 4.2 Ground station geometry and operations

Support:

- Configurable ground station latitude, longitude, and altitude.
- Satellite visibility and line-of-sight calculations.
- Azimuth and elevation calculations.
- Acquisition of Signal (AOS) and Loss of Signal (LOS).
- Time of closest approach and maximum elevation.
- Configurable elevation masks.
- Pass prediction and contact duration.
- Antenna tracking and pointing constraints.
- Multiple simultaneous ground station contacts.
- Ground station scheduling, contention, and handovers.

Distinguish geometric visibility from RF signal acquisition, receiver lock, and usable communications.

Model communications links using explicit states such as unavailable, visible, acquiring, locked, degraded, and lost.

### 4.3 RF fundamentals and dynamic link budgets

Support configurable uplink and downlink parameters, including:

- Carrier frequency and frequency bands, including UHF, L, S, C, X, Ku, and Ka bands.
- Wavelength.
- Transmit power.
- Antenna gain.
- Transmission line and connector losses.
- Bandwidth.
- Bit rate and symbol rate.
- Modulation and coding schemes.
- Receiver noise figure.
- System noise temperature.
- Receiver sensitivity.

Implement and explain:

- Linear power units, dB, dBm, and dBW.
- Effective isotropic radiated power (EIRP).
- Free-space path loss.
- Friis transmission equation.
- Antenna effective aperture.
- Gain-to-noise-temperature ratio (G/T).
- Received signal power.
- Thermal noise and noise spectral density.
- Noise power.
- Carrier-to-noise ratio (C/N).
- Carrier-to-noise-density ratio (C/N0).
- Signal-to-noise ratio (SNR).
- Signal-to-interference-plus-noise ratio (SINR).
- Energy per bit to noise density ratio (Eb/N0).
- Energy per symbol to noise density ratio (Es/N0).
- Required and available link margin.

Generate dynamic link budgets that evolve with orbital geometry, antenna orientation, environmental conditions, and hardware configuration.

Provide transparent breakdowns of every contributing gain and loss.

### 4.4 Antenna systems

Implement progressively more advanced antenna models covering:

- Isotropic and idealized directional antennas.
- Dipole, patch, and parabolic antenna characteristics.
- Antenna radiation patterns.
- Beamwidth and directivity.
- Main lobes and sidelobes.
- Off-axis antenna gain.
- Polarization and polarization mismatch.
- Pointing errors and pointing losses.
- Ground station antenna tracking.
- Spacecraft antenna orientation.
- Optional simplified phased-array and beam-steering models in advanced milestones.

Allow antenna patterns and pointing geometry to influence link budgets and interference calculations.

### 4.5 RF propagation and channel effects

Implement:

- Doppler shift and Doppler rate derived from relative range rate.
- Doppler compensation.
- Propagation delay.
- Atmospheric attenuation.
- Rain attenuation.
- Polarization losses.
- Antenna pointing losses.
- Additive white Gaussian noise.
- Configurable frequency offsets.
- Oscillator drift.
- Phase noise.
- Optional fading, scintillation, and multipath models where physically appropriate.

Introduce receiver acquisition bandwidth, tracking limitations, and loss-of-lock behavior.

Document the physical assumptions, validity ranges, and limitations of every propagation model.

### 4.6 Digital communications and information theory

Cover:

- Analog versus digital communications.
- Carrier frequency, baseband, and intermediate frequency.
- Bit rate, symbol rate, and baud rate.
- Bandwidth and spectral efficiency.
- BPSK, QPSK, FSK, and selected higher-order PSK and QAM schemes.
- Theoretical and simulated bit error rates.
- Symbol error rates.
- Forward error correction.
- Coding gain and coding overhead.
- Shannon channel capacity.
- Packet error rates.
- Adaptive modulation and coding in advanced milestones.

Implement simplified but mathematically correct modulation and demodulation algorithms.

Validate simulated BER against analytical reference curves under appropriate channel assumptions.

### 4.7 Digital signal processing and receiver architecture

Develop selected complex baseband IQ simulations that demonstrate:

- IQ representation.
- Sampling and the Nyquist criterion.
- Aliasing.
- Quantization.
- ADC and DAC concepts.
- FFT and frequency-domain analysis.
- Power spectral density.
- Spectral leakage and windowing.
- Digital filtering.
- Matched filtering.
- Pulse shaping.
- Modulation and demodulation.
- Carrier recovery.
- Frequency synchronization.
- Symbol timing recovery.
- Doppler compensation.

Provide educational models of RF receiver and transmitter components, including:

- Power amplifiers.
- Low-noise amplifiers.
- Mixers.
- Local oscillators.
- Intermediate-frequency stages.
- Filters.
- Automatic gain control.
- ADCs and DACs.
- Modems.

Introduce hardware imperfections such as amplifier saturation, compression, oscillator instability, and receiver noise in later milestones.

Provide interactive constellation diagrams, time-domain waveforms, spectrum displays, waterfall plots, and BER curves.

### 4.8 Interference and spectrum management

Support:

- Multiple simultaneously transmitting satellites and ground stations.
- Configurable external interference sources.
- Co-channel interference.
- Adjacent-channel interference.
- Overlapping frequency allocations.
- Receiver filtering and selectivity.
- Noise floor and interference power.
- Antenna-dependent interference.
- SINR degradation.
- Frequency reuse.
- Configurable transmitter locations, powers, frequencies, and bandwidths.

Demonstrate how interference propagates through the communications chain, affecting receiver performance, BER, packet loss, and mission communications availability.

Use simplified analytical interference models for constellation-wide calculations and detailed baseband simulations for selected links.

### 4.9 End-to-end spacecraft communications

Support simulated spacecraft telemetry and telecommand traffic.

Introduce:

- Selected CCSDS space packet and transfer frame concepts.
- Packetization and framing.
- Synchronization.
- Error detection.
- Forward error correction.
- Packet corruption and packet loss.
- Communications latency.
- Data throughput and goodput.
- Onboard data accumulation.
- Downlink opportunities.
- Command and telemetry queues.
- Ground station scheduling.
- Communications availability.
- Ground station handovers.

Keep protocol-level simulations separate from physical-layer models while allowing physical-layer degradation to influence packet-level outcomes.

Use synthetic spacecraft configurations and publicly documented communications standards.

### 4.10 Fault injection and virtual RF testbed

Eventually allow configurable fault scenarios, including:

- Reduced transmit power.
- Antenna pointing errors.
- Amplifier degradation.
- Receiver noise figure degradation.
- Oscillator drift.
- Frequency misconfiguration.
- Interference.
- Ground station outages.
- Incorrect modulation or coding configuration.
- Receiver acquisition failures.
- Packet corruption.
- Communications scheduling conflicts.

Allow users to observe how faults propagate through individual subsystems and affect end-to-end communications performance.

Provide sufficient diagnostic visibility to identify root causes rather than merely displaying failed links.

Treat this capability as an educational virtual spacecraft RF testbed.

## 5. Simulation fidelity and computational architecture

Design the simulation using multiple levels of fidelity.

### Level 1: Analytical simulation

Efficient orbital geometry, antenna gain, link budgets, Doppler, propagation, and communications availability calculations.

Suitable for real-time simulation of multiple satellites and ground stations.

### Level 2: Statistical and packet-level simulation

Model communications reliability, BER, packet errors, latency, interference, throughput, and scheduling using analytical or statistical channel models.

### Level 3: Complex baseband IQ simulation

Provide detailed waveform generation, noise injection, modulation, demodulation, filtering, FFT, synchronization, and receiver behavior for selected communications links.

Avoid continuously simulating every RF waveform for every satellite.

Allow users to select a particular link for higher-fidelity investigation while the remainder of the constellation operates using lower-fidelity models.

Maintain clear interfaces between simulation fidelity levels.

Separate:

- Physical models.
- Orbital and geometric models.
- Simulation state and time management.
- RF link calculations.
- Channel and interference models.
- DSP models.
- Protocol and packet models.
- Ground network operations.
- Configuration.
- Data export.
- Visualization and user interface.

Prefer deterministic, independently testable simulation components.

## 6. Browser deployment and portfolio requirements

The completed simulation platform must be publicly hostable and interactable through a web browser.

It should serve as a professional engineering portfolio and a sharing tool, allowing other users to explore scenarios without installing development tools.

Prefer a client-side architecture that does not require a continuously running backend server or recurring infrastructure costs.

Evaluate the following provisional technology stack:

- Rust for the core simulation engine.
- WebAssembly and wasm-bindgen for browser execution.
- TypeScript and Vite for the frontend.
- CesiumJS or an appropriate alternative for three-dimensional Earth visualization.
- Plotly.js or an appropriate alternative for engineering plots.
- Web Workers for computationally intensive background tasks.
- Python, NumPy, SciPy, and GNU Radio for independent reference experiments.
- TOML or JSON for scenario configuration.
- GitHub Actions for automated testing and deployment.
- GitHub Pages or an equivalent free static hosting platform.

These technology choices are preferences, not mandatory requirements. Evaluate them against my existing repository conventions, educational goals, implementation complexity, browser compatibility, computational performance, and hosting limitations.

Prefer a shared simulation engine that supports both native headless execution and browser-based execution.

Avoid duplicating engineering calculations between native and browser implementations.

The browser application should eventually include:

- Interactive three-dimensional Earth and constellation visualization.
- Satellite and ground station configuration.
- Active communication link visualization.
- Ground station coverage and visibility.
- Simulation time controls.
- Dynamic RF link budget tables.
- Pass prediction timelines.
- Azimuth and elevation plots.
- Doppler plots.
- Received power and link margin plots.
- Spectrum and waterfall displays.
- IQ constellation diagrams.
- BER and throughput plots.
- Communications diagnostics.
- Fault injection controls.
- Preset educational experiments.
- Shareable scenario URLs or equivalent shareable configuration mechanisms.
- Scenario import and export.
- Numerical result and CSV export.
- Responsive layouts.
- Clear explanations of engineering concepts.

Provide a demonstration mode that allows a new visitor to understand the purpose of the application and run a meaningful scenario within approximately 30 seconds.

Consider browser memory limits, computational performance, third-party imagery licensing, and external service costs.

Avoid unnecessary cloud dependencies.

## 7. Educational methodology

This is a learning-oriented engineering repository, not merely a request to generate a completed application.

Organize development into progressively more advanced educational modules.

Each module should contain:

1. Learning objectives.
2. Prerequisite concepts.
3. Relevant engineering terminology.
4. Mathematical derivations and governing equations.
5. Explicit units and sign conventions.
6. Physical interpretation of the equations.
7. Model assumptions and limitations.
8. References to authoritative technical resources.
9. Worked numerical examples.
10. Guided implementation exercises.
11. Independently verifiable expected results.
12. Unit tests and validation scenarios.
13. Interactive experiments and parameter sweeps.
14. Conceptual assessment questions.
15. Practical spacecraft engineering applications.
16. Optional advanced extensions.

Explain why each model and algorithm is selected, including alternatives and fidelity trade-offs.

Do not hide important engineering calculations behind external libraries without documenting their underlying principles.

Use existing libraries for infrastructure and computational utilities when independently implementing them would provide limited RF educational value.

Prioritize independently implementing fundamental RF models, including link budgets, Doppler, noise, antenna gains, interference, BER calculations, and communications state machines.

Use a hybrid learning approach consisting of:

- Theory and mathematical derivations.
- Guided implementation.
- Independent coding exercises.
- Reference implementations.
- Numerical validation.
- Interactive experiments.
- Engineering documentation.

For important learning topics, distinguish between functionality that AI should scaffold and functionality that I should implement or explain independently.

Do not automatically complete every educational exercise on my behalf.

Maintain a learning progression that is achievable alongside full-time engineering employment, assuming approximately 3–5 hours of study per week.

## 8. Existing software and reference implementation research

Before finalizing the architecture, investigate relevant commercial and open-source engineering software.

Commercial reference products:

- Ansys STK Communications.
- MATLAB Satellite Communications Toolbox.
- Keysight SystemVue.
- FreeFlyer.

Open-source reference products and educational resources:

- GNU Radio.
- PySDR.
- SNS-3.
- OpenSatCom.
- Hypatia.
- NASA GMAT.
- Orekit.
- SatNOGS.

Investigate comparable personal GitHub projects, including the following provisional research leads:

- AadityaMishra1/starlink-sim.
- jman4162/opensatcom.
- Safatreza/LEO_Flyby_Signal_Emulator.
- adeelkhan-learning/NTN-Link-Simulator.
- Alexgichamba/sat-rf-sim.
- whal-e3/OpenVSA.
- henkielp/Orbital-Contact-Analyzer.
- senolgulgonul/linkbudget.

Verify repository existence, accessibility, licensing, implementation maturity, and actual capabilities before relying on these references. Do not assume that README claims represent validated functionality.

Search for additional relevant personal, academic, and professional projects.

Compare:

- Feature coverage.
- Architecture.
- Programming languages.
- Simulation fidelity.
- Numerical methods.
- Validation strategies.
- Educational value.
- Browser deployment.
- Computational performance.
- Licensing.
- Maintenance status.
- Limitations.

Identify which projects can serve as architectural references, independent validation tools, learning resources, or optional dependencies.

Do not blindly reproduce existing implementations.

Do not copy incompatible licensed code or proprietary material.

Identify opportunities to differentiate this project through spacecraft TT&C, configurable multi-satellite scenarios, integrated RF and packet-level simulation, educational documentation, browser accessibility, and system-level fault injection.

Document findings in REFERENCE_IMPLEMENTATIONS.md.

## 9. Validation and engineering quality

Treat numerical correctness and model validation as first-class project requirements.

For each engineering module, identify at least one independent validation method, such as:

- Closed-form analytical calculations.
- Published numerical examples.
- Authoritative technical standards.
- Peer-reviewed references.
- Established simulation software.
- Independent Python or GNU Radio experiments.

Examples include:

- Comparing orbital propagation against analytical solutions or established propagators.
- Comparing ground station pass predictions against independent calculations.
- Comparing free-space path loss against published equations.
- Comparing Doppler against independently calculated range rates.
- Comparing simulated BPSK and QPSK BER against theoretical curves.
- Comparing FFT and spectrum results against known synthetic signals.
- Comparing RF link budgets against independently implemented reference calculations.
- Verifying packet error behavior against documented statistical assumptions.

Include:

- Unit tests.
- Integration tests.
- Regression tests.
- Boundary-condition tests.
- Numerical tolerance definitions.
- Deterministic random seeds where applicable.
- Reproducible scenario configurations.
- Explicit coordinate frame conventions.
- Explicit physical units.
- Model accuracy and limitation documentation.
- Automated test execution through CI.

Never present illustrative or synthetic results as validated engineering outputs.

Clearly distinguish physical models, approximations, assumptions, and placeholder implementations.

## 10. Proposed development progression

Use the following preliminary milestone structure, subject to refinement after repository analysis and reference research.

### Phase 0: Research and architecture

- Review existing educational repositories.
- Research comparable simulation products.
- Define project scope.
- Establish technology stack.
- Establish simulation architecture.
- Establish educational curriculum.
- Define validation strategy.
- Establish browser deployment architecture.
- Define milestone dependencies.

### Phase 1: Orbital mechanics

- Earth model.
- Satellite configuration.
- Coordinate transformations.
- Orbit propagation.
- Native simulation execution.
- Initial browser visualization.

### Phase 2: Ground station geometry

- Ground station configuration.
- Visibility calculations.
- Azimuth and elevation.
- AOS and LOS.
- Pass prediction.
- Ground station tracking.

### Phase 3: Analytical RF communications

- RF units and fundamentals.
- Antenna gain.
- EIRP.
- Free-space path loss.
- Noise temperature and noise figure.
- Dynamic link budgets.
- Link margin and communications availability.

### Phase 4: Propagation and acquisition

- Doppler shift and rate.
- Propagation delay.
- Atmospheric effects.
- Antenna pointing and polarization losses.
- Receiver acquisition and tracking.
- Communications link state machines.

### Phase 5: Digital communications

- Modulation schemes.
- Eb/N0 and Es/N0.
- BER.
- Coding and spectral efficiency.
- Statistical channel models.
- Packet error behavior.

### Phase 6: Multi-satellite RF interference

- Multiple active links.
- Frequency allocation.
- Co-channel and adjacent-channel interference.
- Antenna-dependent interference.
- SINR.
- Communications degradation.

### Phase 7: Detailed signal processing

- Complex baseband IQ simulation.
- Sampling.
- FFT and spectral analysis.
- Filtering.
- Modulation and demodulation.
- Synchronization.
- Receiver architecture and hardware impairments.

### Phase 8: Mission communications

- CCSDS concepts.
- Telemetry and telecommand.
- Packet queues.
- Data accumulation.
- Throughput.
- Ground station scheduling.
- Satellite handovers.

### Phase 9: Virtual RF testbed and portfolio refinement

- System-level fault injection.
- Advanced diagnostics.
- Preset educational scenarios.
- Shareable mission configurations.
- Browser performance optimization.
- Public deployment.
- Documentation and portfolio presentation.

Establish measurable acceptance criteria and learning outcomes for every phase.

Maintain a distinction between the minimum viable simulator, core educational milestones, and optional advanced extensions.

## 11. Repository documentation and persistent AI workflow

Establish persistent project documentation so future AI-assisted development sessions can resume without reconstructing the entire project context.

Evaluate consistency with my existing repositories before finalizing filenames and structure.

Suggested documents:

- README.md: project overview, setup, usage, and public demonstration.
- AGENTS.md: persistent AI development instructions.
- ARCHITECTURE.md: system design and component interfaces.
- CURRICULUM.md: structured engineering learning progression.
- ROADMAP.md: implementation milestones and dependencies.
- PROGRESS.md: completed work, current state, and next actions.
- REFERENCE_IMPLEMENTATIONS.md: existing software research.
- VALIDATION.md: numerical validation methods and results.
- ASSUMPTIONS.md: physical models, simplifications, and limitations.
- DECISIONS.md: significant architectural decisions and trade-offs.
- GLOSSARY.md: RF and spacecraft communications terminology.

Maintain concise, useful documentation rather than generating redundant files.

Keep milestone status, architectural decisions, unresolved questions, and validation results current.

Organize development tasks so future Codex sessions can work on narrowly scoped milestones without repeatedly consuming context on the entire project.

Avoid excessive token consumption through unnecessary repository-wide rewrites, duplicated documentation, premature implementation, or repeated explanations of unchanged architecture.

## 12. Instructions for the initial Codex session

The initial session is primarily a research, requirements, architecture, and curriculum planning session.

Do not implement the entire simulator immediately.

Perform the following tasks:

1. Inspect the current repository and my other accessible educational repositories.
2. Summarize relevant repository conventions and learning structures.
3. Research and verify comparable commercial and open-source software.
4. Identify relevant reference implementations and validation tools.
5. Refine the project requirements.
6. Propose an appropriate technology stack and justify the choices.
7. Produce a system architecture and module dependency diagram.
8. Define the boundaries between analytical, statistical, and waveform-level simulation.
9. Establish the browser deployment strategy.
10. Produce a structured RF engineering curriculum.
11. Define incremental implementation milestones.
12. Establish numerical validation methods and acceptance criteria.
13. Identify major technical risks, unresolved decisions, and scope limitations.
14. Create the initial persistent project documentation.
15. Recommend the first implementation task and first educational exercise.

Make reasonable, reversible assumptions where necessary and document them.

Do not block the initial planning session on minor ambiguities.

Ask for clarification only when a missing decision would materially change the architecture, educational methodology, or project scope.

Do not modify unrelated repositories or use proprietary employer information.

Use publicly available references and synthetic mission scenarios.

At the conclusion of the initial session, provide a concise summary of:

- What was researched.
- What repository conventions were identified.
- What documentation was created.
- The proposed architecture.
- The proposed learning progression.
- Major decisions and trade-offs.
- Unverified assumptions and limitations.
- The recommended next task.

Stop after establishing the initial project foundation and present the proposed plan for review before substantial implementation.

## 13. Definition of project success

The project is successful if:

- I can independently explain the fundamental engineering calculations.
- I can implement, debug, and validate important RF simulation components.
- The simulator produces reproducible and numerically defensible results.
- The architecture supports progressively higher simulation fidelity.
- Individual engineering modules are independently testable.
- The browser application demonstrates meaningful spacecraft communications behavior.
- Other engineers can configure and share simulation scenarios without installing software.
- The repository demonstrates both engineering depth and professional software development practices.
- The project complements my existing spacecraft simulation and embedded systems learning projects.

The ultimate goal is to become more capable at spacecraft RF communications and simulation engineering, with a publicly accessible application that demonstrates the knowledge acquired throughout that process.
