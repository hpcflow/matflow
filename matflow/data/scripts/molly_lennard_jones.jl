using Molly

# Start on a small cubic lattice with zero net momentum.
coords = vec([SVector(x, y, z) * u"nm" for x in (0.5, 0.9), y in (0.5, 0.9), z in (0.5, 0.9)])
velocities = [SVector(isodd(i) ? 0.08 : -0.08, 0.0, 0.0) * u"nm/ps" for i in eachindex(coords)]
atom = Atom(mass=39.948u"g/mol", σ=0.34u"nm", ϵ=0.997u"kJ/mol")
sample_interval = 10
dt_ps = 0.001
system = System(
    atoms=fill(atom, length(coords)),
    coords=coords,
    velocities=velocities,
    boundary=CubicBoundary(2.0u"nm"),
    pairwise_inters=(LennardJones(use_neighbors=false),),
    loggers=(energy=TotalEnergyLogger(sample_interval),),
)

simulate!(system, VelocityVerlet(dt=dt_ps * u"ps"), 100; n_threads=1, show_progress=false)

open("molly_energy.csv", "w") do file
    println(file, "step,time_ps,total_energy_kj_per_mol")
    for (index, energy) in enumerate(values(system.loggers.energy))
        step = (index - 1) * sample_interval
        println(file, step, ",", step * dt_ps, ",", ustrip(u"kJ/mol", energy))
    end
end
