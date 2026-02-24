import randomMesh
import checkMesh
import statisticsTotal

if __name__ == "__main__":
    # mesh = randomMesh.generate_mesh()
    # print("mash = ", mesh)
    # result = checkMesh.generate_line_results(mesh)
    # print("result: ", result)
    # total = statisticsTotal.calc_total(result)
    # print("total: ", total)

    round = 100000
    end = 0

    result = []
    iTotal = 0
    for r in range(round):
        # print(r)
        mesh = randomMesh.generate_mesh()
        result = checkMesh.generate_line_results(mesh)
        total = statisticsTotal.calc_total(result)
        print("id: ", r)
        print("score: ", total)
        end += total
    
    print("endScore: ", end)
    print("RTP: ", (round - end) / round)
    