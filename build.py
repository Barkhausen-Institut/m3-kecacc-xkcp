def build(gen, env):
    for sf in [True, False]:
        env = env.new(env['ISA'], sf)
        env['CXXFLAGS'] += [
            '-std=c++17',           # C++17 is needed for template<auto ...>
            '-Wno-sign-conversion',  # silence warnings
        ]
        files = ['kecacc-xkcp.cc', 'xkcp/KeccakP-1600-opt64.c']
        lib = env.static_lib(gen, out='kecacc-xkcp-' + str(sf), ins=files)
        env.install_as(gen, env['LIBDIR']+'/libkecacc-xkcp.a', lib)
