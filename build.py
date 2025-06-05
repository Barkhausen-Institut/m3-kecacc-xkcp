def build(gen, env):
    for isa in ['riscv32', 'riscv64']:
        for sf in [True, False]:
            env = env.new(isa, sf)
            env['CXXFLAGS'] += [
                '-std=c++17',           # C++17 is needed for template<auto ...>
                '-Wno-sign-conversion',  # silence warnings
            ]
            files = ['kecacc-xkcp.cc', 'xkcp/KeccakP-1600-opt64.c']
            lib = env.static_lib(gen, out='kecacc-xkcp-' + isa + '-' + str(sf), ins=files)
            env.install_as(gen, env['LIBDIR'] + '/libkecacc-xkcp.a', lib)
